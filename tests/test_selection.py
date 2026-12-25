"""Fixed rules, checklist, "Also released" list and saved decisions."""

import asyncio
import json
from datetime import date, datetime, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest
from pydantic import ValidationError
from rich.console import Console

from src.ai.analyzer import ContentAnalyzer
from src.ai.summarizer import DailySummarizer
from src.models import Config, ContentItem, FilteringConfig, SelectionRule, SourceType
from src.orchestrator import HorizonOrchestrator
from src.selection import (
    QUESTIONS, apply_rules, checklist_score, is_must, plain_text, readable,
)
from src.storage.manager import StorageManager

CONFIG = Config.model_validate_json(Path("data/config.github.json").read_text(encoding="utf-8"))
NO = dict.fromkeys(QUESTIONS, False)


def item(title, content="", source="github", feed=None, category=None, url=None):
    return ContentItem(
        id=url or title, source_type=SourceType(source), title=title,
        url=url or "https://e.com/" + str(abs(hash(title))), content=content,
        published_at=datetime(2026, 12, 24, tzinfo=timezone.utc),
        metadata={"feed_name": feed, "category": category},
    )


@pytest.mark.parametrize("expected, entry", [
    ("must", item("2026.12: Under cover", feed="Home Assistant blog", source="rss")),
    ("must", item("Critical security update in Home Assistant 2026.12.2", feed="Home Assistant blog", source="rss")),
    ("must", item("home-assistant/supervisor released 2026.12.3", "## Security update\n\nReplaces orjson")),
    ("must", item("home-assistant/operating-system released 18.5", "Picks up the fix for CVE-2026-98432")),
    ("must", item("home-assistant/supervisor released 2026.11.0", "## :boom: Breaking Changes\n\n- x")),
    ("must", item("Retiring GPT-5.6 Sol and Terra in Codex", feed="Codex changelog", source="rss")),
    ("must", item("2.1.354", "<ul><li>Added Claude Opus 5.6 (<code>x</code>)</li></ul>", "rss", "Claude Code changelog")),
    ("must", item("Claude Opus 5.6", source="hackernews")),
    (None, item("Claude Opus 5.6 broke my workflow", source="hackernews")),
    (None, item("homeassistant-ai/ha-mcp released v9.5.0", "### Fixed\n- **docker**: Install Debian security updates")),
    (None, item("openai/openai-agents-python released v0.28.0", "I found no breaking change")),
    (None, item("anthropics/claude-agent-sdk-python released v0.2.194", "### New Features\n\n- x")),
    (None, item("home-assistant/supervisor released 2026.12.1", "## :sparkles: New Features\n- x")),
    (None, item("obra/superpowers released v7.0.2", "Plans are shorter.")),
    (None, item("2.1.358", "<ul><li>Windows: Improved auto mode</li></ul>", "rss", "Claude Code changelog")),
    ("also", item("2.1.357", "<ul><li>Bug fixes and reliability improvements</li></ul>", "rss", "Claude Code changelog")),
    ("also", item("anthropics/claude-agent-sdk-python released v0.2.205", "**PyPI:** x")),
    ("also", item("home-assistant/core released 2026.12.3", "- Only add PLAY_MEDIA to devices")),
    ("also", item("home-assistant/core released 2026.12.0", "15 new integrations")),
    ("also", item("Codex CLI Release: 0.177.1", "<h2>Changelog</h2>", "rss", "Codex changelog")),
    ("also", item("strands-agents/sdk-python released harness-cli/v0.7.2", "### Features")),
    (None, item("strands-agents/sdk-python released python/v1.71.0", "### Features")),
])
def test_published_rules(expected, entry):
    apply_rules([entry], CONFIG.filtering.rules)
    assert entry.metadata.get("rule_action") == expected


def test_invalid_rule_is_refused():
    with pytest.raises(ValidationError):
        SelectionRule(name="x", action="must", title="(")


def test_long_notes_keep_later_key_lines():
    notes = "<ul>" + "<li>small fix</li>" * 100 + "<li>Removed the old API, <a href='https://x'>see</a></li></ul>"
    text = readable(notes, 100)
    assert text.startswith("small fix\nsmall fix") and text.endswith("Removed the old API, see")
    assert plain_text("a [link](https://e.com/x) if a < b") == "a link if a < b"


@pytest.mark.parametrize("yes, passes", [
    ((), False), (("on_topic",), False), (("needs_action", "new_capability"), False),
    (("on_topic", "useful_practice"), True), (("on_topic", "new_capability"), True),
    (("on_topic", "new_capability", "routine"), False), (("on_topic", "needs_action", "routine"), True),
])
def test_checklist_decides(yes, passes):
    score = checklist_score({**NO, **dict.fromkeys(yes, True)})
    assert (score >= CONFIG.filtering.ai_score_threshold) is passes


def test_analyzer_needs_every_answer(monkeypatch):
    monkeypatch.setattr(ContentAnalyzer._analyze_item.retry, "sleep", lambda s: asyncio.sleep(0))
    answers = {**NO, "n": 1, "on_topic": True, "new_capability": True, "summary": "s", "reason": "r"}

    class Client:
        async def complete(self, system, user):
            return json.dumps({"items": [answers]})

    good, bad = item("a"), item("b")
    asyncio.run(ContentAnalyzer(Client()).analyze_batch([good]))
    assert good.ai_score == 7.0 and good.metadata["checklist"]["new_capability"] is True
    answers["routine"] = "maybe"
    asyncio.run(ContentAnalyzer(Client()).analyze_batch([bad]))
    assert bad.ai_score == 0.0


def run_day(tmp_path, monkeypatch, items, answer, duplicates="[]", **filtering):
    """Run the whole workflow with a fake model; returns (briefing, decisions, titles the AI saw)."""
    monkeypatch.chdir(tmp_path)
    seen = []

    class Client:
        async def complete(self, system, user):
            if "duplicates" in user:
                return '{"duplicates": %s}' % duplicates
            titles = [part.split("\n")[0] for part in user.split("\nTitle: ")[1:]]
            seen.extend(titles)
            return json.dumps({"items": [
                {**NO, **dict.fromkeys(answer(t), True), "n": n, "summary": t, "reason": "r"}
                for n, t in enumerate(titles, 1)
            ]})

    async def enrich(self, items):
        pass

    async def fetch(self, since):
        return items

    monkeypatch.setattr("src.orchestrator.create_ai_client", lambda ai: Client())
    monkeypatch.setattr(HorizonOrchestrator, "_enrich_important_items", enrich)
    monkeypatch.setattr(HorizonOrchestrator, "fetch_all_sources", fetch)
    config = CONFIG.model_copy(deep=True)
    config.filtering = config.filtering.model_copy(update=filtering)
    asyncio.run(HorizonOrchestrator(config, StorageManager("data")).run())
    post = next(Path("docs/_posts").glob("*.md")).read_text(encoding="utf-8")
    saved = json.loads(next(Path("data/decisions").glob("*.json")).read_text(encoding="utf-8"))
    return post, {d["title"]: d for d in saved}, seen


def test_whole_run(tmp_path, monkeypatch):
    items = [
        item("Good story", source="hackernews"), item("Same story", source="hackernews"),
        item("Off topic", source="hackernews"), item("Third story", source="hackernews"),
        item("home-assistant/supervisor released 2026.12.3", "## Security update", category="home-assistant"),
        item("home-assistant/core released 2026.12.3", "- Fix", category="home-assistant"),
    ]
    post, decisions, seen = run_day(
        tmp_path, monkeypatch, items,
        lambda t: () if t == "Off topic" else ("on_topic", "useful_practice"),
        # order: the rule's item is 0; the AI wrongly tries to fold it into 1, and 2 into 1
        duplicates="[[1, 0, 2]]", max_items=2,
    )
    assert {t: d["decision"] for t, d in decisions.items()} == {
        "Good story": "in", "Same story": "out: same story as another", "Off topic": "out",
        "Third story": "out: over the limit",
        "home-assistant/supervisor released 2026.12.3": "in",
        "home-assistant/core released 2026.12.3": "also released",
    }
    assert seen == ["Good story", "Same story", "Off topic", "Third story"]
    assert post.index("supervisor released") < post.index("Good story")
    assert "## Also released" in post.split("Good story")[-1]
    assert decisions["Off topic"]["answers"]["on_topic"] is False


def test_rule_items_ignore_limits(tmp_path, monkeypatch):
    items = [item(f"home-assistant/supervisor released 1.{n}.0", "## Security update", category="home-assistant") for n in range(6)]
    _, decisions, seen = run_day(tmp_path, monkeypatch, items, lambda t: (), max_items=2)
    assert {d["decision"] for d in decisions.values()} == {"in"} and not seen


def test_also_released_is_not_repeated_next_day(tmp_path):
    entry = item("0.177.1", source="rss", feed="Codex changelog", url="https://e.com/log#1")
    text = asyncio.run(DailySummarizer().generate_summary([], "2026-12-23", 1, also_released=[entry]))
    assert "- [Codex changelog 0.177.1](https://e.com/log#1) · Dec 24" in text
    (tmp_path / "2026-12-23-summary-en.md").write_text(text, encoding="utf-8")
    o = HorizonOrchestrator.__new__(HorizonOrchestrator)
    o.config = SimpleNamespace(filtering=FilteringConfig(skip_published_days=7))
    o.console = Console()
    assert o.drop_published([entry], tmp_path, date(2026, 12, 24)) == []


def test_rules_are_off_by_default():
    entry = item("home-assistant/core released 2026.12.3")
    apply_rules([entry], FilteringConfig().rules)
    assert not is_must(entry) and "rule_action" not in entry.metadata
