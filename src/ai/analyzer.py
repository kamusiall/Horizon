"""Content analysis using AI."""

import asyncio
import json
import re
import secrets
from typing import List, Optional
from tenacity import retry, stop_after_attempt, wait_exponential
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn, MofNCompleteColumn

from .client import AIClient
from .prompts import CONTENT_ANALYSIS_ITEM, CONTENT_ANALYSIS_SYSTEM, CONTENT_ANALYSIS_USER
from .utils import parse_json_response
from ..models import ContentItem
from ..selection import QUESTIONS, checklist_score, readable

DEFAULT_THROTTLE_SEC = 0.0
TEXT_LIMIT = 6000


class ContentAnalyzer:
    """Analyzes content items using AI to determine importance."""

    def __init__(self, ai_client: AIClient):
        self.client = ai_client

    @staticmethod
    def _parse_json_response(response: str) -> Optional[dict]:
        """Try multiple strategies to extract a JSON object from an AI response.

        Returns the parsed dict, or None if all strategies fail.
        """
        return parse_json_response(response)

    def _get_throttle_sec(self) -> float:
        """Return the configured inter-item throttle, clamped to zero or above."""
        config = getattr(self.client, "config", None)
        throttle_sec = getattr(config, "throttle_sec", DEFAULT_THROTTLE_SEC)
        return max(throttle_sec, 0.0)

    def _get_concurrency(self) -> int:
        """Return the configured analysis concurrency, clamped to 1 or above."""
        config = getattr(self.client, "config", None)
        concurrency = getattr(config, "analysis_concurrency", 1)
        return max(concurrency, 1)

    def _get_group_size(self) -> int:
        """Return how many items share one request, clamped to 1 or above."""
        config = getattr(self.client, "config", None)
        return max(getattr(config, "analysis_group_size", 1), 1)

    async def analyze_batch(self, items: List[ContentItem]) -> List[ContentItem]:
        throttle_sec = self._get_throttle_sec()
        concurrency = self._get_concurrency()
        semaphore = asyncio.Semaphore(concurrency)
        size = self._get_group_size()
        groups = [items[i:i + size] for i in range(0, len(items), size)]

        async def _process(group: List[ContentItem], index: int, progress_task) -> None:
            async with semaphore:
                left = group
                if len(group) > 1:
                    try:
                        left = await self._ask(group)
                    except Exception as e:
                        print(f"Group of {len(group)} not judged ({type(e).__name__}); asking one by one")
                for item in left:
                    try:
                        await self._analyze_item(item)
                    except Exception as e:
                        print(f"Error analyzing item {item.id}: {e}")
                        item.ai_score = 0.0
                        item.ai_reason = "Analysis failed"
                        item.ai_summary = item.title
                if throttle_sec > 0 and index < len(groups) - 1:
                    await asyncio.sleep(throttle_sec)
            progress.advance(progress_task, len(group))

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            MofNCompleteColumn(),
            transient=True,
        ) as progress:
            task = progress.add_task("Analyzing", total=len(items))
            await asyncio.gather(*(_process(group, i, task) for i, group in enumerate(groups)))

        return items

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(min=2, max=10)
    )
    async def _analyze_item(self, item: ContentItem) -> None:
        """Analyze a single content item.

        Args:
            item: Content item to analyze (modified in-place)
        """
        if await self._ask([item]):
            raise ValueError("no clear yes/no answers")

    @staticmethod
    def _item_prompt(item: ContentItem) -> str:
        """The part of the request that describes one item."""
        # Prepare content section
        content_section = ""
        if item.content:
            # Split off comments if present
            content_text = item.content
            if "--- Top Comments ---" in content_text:
                main, comments_part = content_text.split("--- Top Comments ---", 1)
                content_section = f"Content: {readable(main, TEXT_LIMIT)}"
            else:
                content_section = f"Content: {readable(content_text, TEXT_LIMIT)}"

        # Prepare discussion section (comments, engagement)
        discussion_parts = []
        if item.content and "--- Top Comments ---" in item.content:
            comments_part = item.content.split("--- Top Comments ---", 1)[1]
            discussion_parts.append(f"Community Comments:\n{comments_part[:1500]}")

        meta = item.metadata
        engagement_items = []
        if meta.get("score"):
            engagement_items.append(f"score: {meta['score']}")
        if meta.get("descendants"):
            engagement_items.append(f"{meta['descendants']} comments")
        if meta.get("favorite_count"):
            engagement_items.append(f"{meta['favorite_count']} likes")
        if meta.get("retweet_count"):
            engagement_items.append(f"{meta['retweet_count']} retweets")
        if meta.get("reply_count"):
            engagement_items.append(f"{meta['reply_count']} replies")
        if meta.get("views"):
            engagement_items.append(f"{meta['views']} views")
        if meta.get("bookmarks"):
            engagement_items.append(f"{meta['bookmarks']} bookmarks")
        if meta.get("upvote_ratio"):
            engagement_items.append(f"upvote ratio: {meta['upvote_ratio']:.0%}")
        if engagement_items:
            discussion_parts.append(f"Engagement: {', '.join(engagement_items)}")
        if meta.get("discussion_url"):
            discussion_parts.append(f"Discussion: {meta['discussion_url']}")
        if meta.get("community_note"):
            discussion_parts.append(f"Community Note: {meta['community_note']}")

        discussion_section = "\n".join(discussion_parts) if discussion_parts else ""

        return CONTENT_ANALYSIS_ITEM.format(
            title=item.title,
            source=f"{item.source_type.value}",
            author=item.author or "Unknown",
            url=str(item.url),
            content_section=content_section,
            discussion_section=discussion_section
        )

    async def _ask(self, items: List[ContentItem]) -> List[ContentItem]:
        """Ask about the items in one request; returns those without a complete answer."""
        marker = secrets.token_hex(4)  # untrusted text cannot guess it and pose as another item
        response = await self.client.complete(
            system=CONTENT_ANALYSIS_SYSTEM,
            user=CONTENT_ANALYSIS_USER.format(
                count=len(items),
                marker=marker,
                items="\n\n".join(
                    f"=== {marker} ITEM {n} ===\n{self._item_prompt(item)}"
                    for n, item in enumerate(items, 1)
                ),
            ),
        )
        result = self._parse_json_response(response)
        entries = result.get("items") if isinstance(result, dict) else None
        by_number = {}
        for entry in entries if isinstance(entries, list) else []:
            if isinstance(entry, dict):
                by_number.setdefault(entry.get("n"), []).append(entry)

        left = []
        for n, item in enumerate(items, 1):
            found = by_number.get(n, [])
            answers = {q: found[0].get(q) for q in QUESTIONS} if len(found) == 1 else {}
            if not answers or not all(isinstance(a, bool) for a in answers.values()):
                left.append(item)
                continue
            item.metadata["checklist"] = answers
            item.ai_score = checklist_score(answers)
            item.ai_reason = found[0].get("reason") or ""
            item.ai_summary = found[0].get("summary") or item.title
            item.ai_tags = found[0].get("tags") or []
        return left
