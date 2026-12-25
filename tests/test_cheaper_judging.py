"""Grouped judging, remembered rejections and half-price batches."""

import asyncio
import json
from types import SimpleNamespace

import pytest

from src.ai.analyzer import ContentAnalyzer
from src.ai.client import AnthropicClient, _Batches
from src.models import AIConfig, ContentItem, SourceType
from src.selection import QUESTIONS, REJECTED_BEFORE, decision_records, reuse_rejections

NO = dict.fromkeys(QUESTIONS, False)


def item(n, content="text", points=None):
    return ContentItem(
        id=f"i{n}", source_type=SourceType.HACKERNEWS, title=f"T{n}", url=f"https://e.com/{n}",
        content=content, metadata={"score": points} if points else {},
    )


def judge(items, reply, size=3):
    """`reply(titles)` gives the entries, or raises. Returns the titles of each request."""
    calls = []

    class Client:
        config = SimpleNamespace(analysis_group_size=size, analysis_concurrency=1)

        async def complete(self, system, user):
            titles = [p.split("\n")[0] for p in user.split("\nTitle: ")[1:]]
            calls.append(titles)
            return json.dumps({"items": reply(titles)})

    asyncio.run(ContentAnalyzer(Client()).analyze_batch(items))
    return calls


def yes(n, **more):
    return {**NO, "n": n, "on_topic": True, "useful_practice": True, "reason": "r", **more}


def test_items_share_requests_and_keep_their_own_answers():
    items = [item(n) for n in range(5)]
    calls = judge(items, lambda t: [yes(n, summary=x) for n, x in reversed(list(enumerate(t, 1)))])
    assert calls == [["T0", "T1", "T2"], ["T3", "T4"]]
    assert [(i.ai_score, i.ai_summary) for i in items] == [(6.0, f"T{n}") for n in range(5)]


@pytest.mark.parametrize("second", [[], [yes(2, routine="?")], [yes(2), yes(2)]])
def test_only_an_item_without_one_clear_answer_is_asked_again(second):
    items = [item(n) for n in range(3)]
    calls = judge(items, lambda t: [yes(1)] if len(t) == 1 else [yes(1), *second, yes(3)])
    assert calls == [["T0", "T1", "T2"], ["T1"]]
    assert [i.ai_score for i in items] == [6.0] * 3


def test_a_failed_group_is_asked_one_by_one():
    def reply(titles):
        if len(titles) > 1:
            raise ValueError("cut off")
        return [yes(1)]

    items = [item(n) for n in range(3)]
    assert judge(items, reply)[1:] == [["T0"], ["T1"], ["T2"]]
    assert [i.ai_score for i in items] == [6.0] * 3


def rejected(entry):
    entry.metadata["checklist"], entry.ai_score, entry.ai_reason = dict(NO), 1.0, "off topic"
    return decision_records([entry], [], [], [], 100)


def test_rejection_is_remembered_and_passed_on():
    first = rejected(item(1, "body\n--- Top Comments ---\nold", points=100))
    again = item(1, "body\n--- Top Comments ---\nnew", points=150)
    reuse_rejections([again], first)
    assert again.metadata["remembered"] and again.ai_score == 1.0
    second = decision_records([again], [], [], [], 100)
    assert (second[0]["decision"], second[0]["points"]) == (REJECTED_BEFORE, 100)
    third = item(1, "body", points=199)
    reuse_rejections([third], second)
    assert third.metadata["remembered"]


@pytest.mark.parametrize("now, change", [
    (item(1, "body", points=200), {}),
    (item(1, "edited", points=100), {}),
    (item(2, "body", points=100), {}),
    (item(1, "body", points=100), {"decision": "in"}),
    (item(1, "body", points=100), {"decision": "out: over the limit"}),
    (item(1, "body", points=100), {"answers": None}),
])
def test_other_items_are_judged_again(now, change):
    before = rejected(item(1, "body", points=100))
    before[0].update(change)
    reuse_rejections([now], before)
    assert "remembered" not in now.metadata


class FakeBatches:
    """Answers "even" requests; `ends` False means the batch never finishes."""

    def __init__(self, ends=True, broken=False):
        self.ends, self.broken, self.sizes, self.cancelled = ends, broken, [], False

    async def create(self, requests):
        if self.broken:
            raise RuntimeError("no batches")
        self.requests = requests
        self.sizes.append(len(requests))
        return SimpleNamespace(id="b", processing_status="in_progress")

    async def retrieve(self, batch_id):
        return SimpleNamespace(id="b", processing_status="ended" if self.ends else "in_progress")

    async def cancel(self, batch_id):
        self.cancelled = True

    async def results(self, batch_id):
        async def entries():
            for r in reversed(self.requests):
                text = r["params"]["messages"][0]["content"]
                ok = int(text) % 2 == 0
                yield SimpleNamespace(custom_id=r["custom_id"], result=SimpleNamespace(
                    type="succeeded" if ok else "errored", message=message(f"batch {text}")))
        return entries()


def message(text):
    return SimpleNamespace(content=[SimpleNamespace(type="text", text=text)], stop_reason="end_turn", usage=None)


def ask(monkeypatch, batches, questions, wait_minutes=1.0):
    monkeypatch.setenv("KEY", "test")
    monkeypatch.setattr(_Batches, "GATHER_SEC", 0.01)
    monkeypatch.setattr(_Batches, "POLL_SEC", 0.01)
    monkeypatch.setattr(_Batches, "_deadline", None)
    client = AnthropicClient(AIConfig(
        provider="anthropic", model="m", api_key_env="KEY", batch_wait_minutes=wait_minutes))

    async def create(**params):
        return message(f"direct {params['messages'][0]['content']}")

    client.batches.client = SimpleNamespace(messages=SimpleNamespace(batches=batches))
    client.client = SimpleNamespace(messages=SimpleNamespace(create=create))

    async def run():
        return await asyncio.gather(*(client.complete("s", str(q)) for q in questions))

    return asyncio.run(run()), client


def test_requests_share_one_batch_and_failed_ones_are_asked_directly(monkeypatch):
    batches = FakeBatches()
    answers, _ = ask(monkeypatch, batches, range(4))
    assert answers == ["batch 0", "direct 1", "batch 2", "direct 3"] and batches.sizes == [4]


def test_slow_batch_is_cancelled_and_later_requests_do_not_wait(monkeypatch):
    batches = FakeBatches(ends=False)
    answers, client = ask(monkeypatch, batches, [0, 2], wait_minutes=0.001)
    assert answers == ["direct 0", "direct 2"] and batches.cancelled
    assert asyncio.run(client.complete("s", "4")) == "direct 4" and batches.sizes == [2]


def test_broken_batch_service_falls_back(monkeypatch):
    assert ask(monkeypatch, FakeBatches(broken=True), [0])[0] == ["direct 0"]
