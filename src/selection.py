"""Fixed rules around the AI: which items skip it, what text it reads, how its answers count."""

import hashlib
import html
import re
from typing import Iterable, List, Optional

from .ai.prompts import CONTENT_ANALYSIS_SYSTEM
from .models import ContentItem, SelectionRule

MUST = "must"  # always in the briefing, whatever the AI thinks
ALSO = "also"  # only a link under "Also released", never sent to the AI

REJECTED_BEFORE = "out: rejected in an earlier run"

QUESTIONS = ("on_topic", "needs_action", "new_capability", "useful_practice", "routine")

_KEY_LINE = re.compile(
    r"breaking|security|vulnerab|\bCVE-|\bGHSA-|deprecat|\bremoved\b|no longer|migrat", re.I
)


def plain_text(content: Optional[str]) -> str:
    """Drop HTML tags and link addresses, which are most of a long changelog."""
    text = re.sub(r"<!--.*?-->", "", content or "", flags=re.S)
    text = re.sub(r"</?(?:p|li|ul|ol|h\d|br|div|tr|pre)\b[^>]*>", "\n", text, flags=re.I)
    text = re.sub(r"</?[a-z][^>]*>", "", text, flags=re.I)
    text = html.unescape(text)
    text = re.sub(r"\[([^\[\]]*)\]\([^()\s]*\)", r"\1", text)
    return re.sub(r"\s*\n\s*", "\n", text).strip()


def readable(content: Optional[str], limit: int) -> str:
    """The first `limit` characters, plus later lines about security, breaking or removed things."""
    text = plain_text(content)
    if len(text) <= limit:
        return text
    later = [line[:300] for line in text[limit:].split("\n") if _KEY_LINE.search(line)]
    head = text[:limit]
    if not later:
        return head
    return f"{head}\n[...] Later lines on security, breaking changes or removals:\n" + "\n".join(later)[:1500]


def match_rule(item: ContentItem, rules: Iterable[SelectionRule]) -> Optional[SelectionRule]:
    """The first rule whose every condition fits the item."""
    text = None
    for rule in rules:
        if rule.sources and item.source_type.value not in rule.sources:
            continue
        if rule.feeds and item.metadata.get("feed_name") not in rule.feeds:
            continue
        if rule.categories and item.metadata.get("category") not in rule.categories:
            continue
        if rule.title and not re.search(rule.title, item.title):
            continue
        if rule.text or rule.not_text:
            text = plain_text(item.content) if text is None else text
            if rule.text and not re.search(rule.text, text):
                continue
            if rule.not_text and re.search(rule.not_text, text):
                continue
        return rule
    return None


def apply_rules(items: List[ContentItem], rules: List[SelectionRule]) -> None:
    """Mark items decided by a rule in ``metadata["rule_action"]`` and ``["rule"]``."""
    for item in items:
        rule = match_rule(item, rules)
        if rule is None:
            continue
        item.metadata["rule_action"] = rule.action
        item.metadata["rule"] = rule.name
        if rule.action == MUST:
            item.ai_score = 10.0
            item.ai_reason = f"Always included: {rule.name}"
            item.ai_summary = " ".join(plain_text(item.content).split())[:300] or item.title


def is_must(item: ContentItem) -> bool:
    return item.metadata.get("rule_action") == MUST


def checklist_score(answers: dict) -> float:
    """Turn the yes/no answers into 0-10. With a threshold of 6, an on-topic item needs one more yes."""
    if not answers["on_topic"]:
        return 1.0
    if answers["routine"] and not answers["needs_action"]:
        return 3.0
    points = 5 + 3 * answers["needs_action"] + 2 * answers["new_capability"] + answers["useful_practice"]
    return float(min(points, 10))


def fingerprint(item: ContentItem) -> str:
    """Changes when the item's own text or the questions change; comments do not count."""
    text = plain_text((item.content or "").split("--- Top Comments ---")[0])
    return hashlib.sha256("\0".join((CONTENT_ANALYSIS_SYSTEM, item.title, text)).encode()).hexdigest()[:16]


def _points(item: ContentItem) -> float:
    return item.metadata.get("score") or 0


def reuse_rejections(items: List[ContentItem], previous: List[dict]) -> None:
    """Keep the last run's rejection unless the text changed or the item's points doubled."""
    rejected = {
        p.get("id"): p for p in previous
        if p.get("answers") and p.get("decision") in ("out", REJECTED_BEFORE)
    }
    for item in items:
        before = rejected.get(item.id)
        if not before or before.get("fingerprint") != fingerprint(item):
            continue
        points = before.get("points") or 0
        if _points(item) and _points(item) >= 2 * points:
            continue
        item.metadata.update(remembered=True, checklist=before["answers"], judged_points=points)
        item.ai_score = before.get("score") or 0.0
        item.ai_reason = before.get("reason")


def decision_records(
    items: List[ContentItem], passed: List[ContentItem], unique: List[ContentItem],
    selected: List[ContentItem], text_limit: int,
) -> List[dict]:
    """One record per item: what was decided and why, with the text the decision was based on."""
    passed_ids, unique_ids, selected_ids = ({i.id for i in group} for group in (passed, unique, selected))

    def decision(item: ContentItem) -> str:
        if item.metadata.get("rule_action") == ALSO:
            return "also released"
        if item.id in selected_ids:
            return "in"
        if item.id in unique_ids:
            return "out: over the limit"
        if item.id in passed_ids:
            return "out: same story as another"
        if item.metadata.get("remembered"):
            return REJECTED_BEFORE
        return "out"

    return [
        {
            "decision": decision(item),
            "id": item.id,
            "fingerprint": fingerprint(item),
            "points": item.metadata.get("judged_points", _points(item)),
            "title": item.title,
            "url": str(item.url),
            "source": item.metadata.get("feed_name") or item.source_type.value,
            "category": item.metadata.get("category"),
            "rule": item.metadata.get("rule"),
            "score": item.ai_score,
            "answers": item.metadata.get("checklist"),
            "reason": item.ai_reason,
            "text": readable(item.content, text_limit),
        }
        for item in items
    ]
