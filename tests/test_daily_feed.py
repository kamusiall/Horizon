"""Repeat filter, prerelease filter and URL merging used by the daily feed."""

import asyncio
import json
from datetime import date, datetime, timezone
from pathlib import Path
from types import SimpleNamespace

import feedparser
import httpx
from rich.console import Console

from src.ai.enricher import ContentEnricher
from src.models import Config, ContentItem, FilteringConfig, GitHubSourceConfig, SourceType
from src.orchestrator import HorizonOrchestrator
from src.scrapers.github import GitHubScraper
from src.scrapers.rss import RSSScraper

TODAY = date(2026, 12, 24)


def item(url: str) -> ContentItem:
    return ContentItem(
        id=url, source_type=SourceType.RSS, title=url, url=url, content="x",
        published_at=datetime.now(timezone.utc),
    )


def orchestrator(days: int) -> HorizonOrchestrator:
    o = HorizonOrchestrator.__new__(HorizonOrchestrator)
    o.config = SimpleNamespace(filtering=FilteringConfig(skip_published_days=days))
    o.console = Console(record=True)
    return o


def post(folder: Path, day: str, url: str) -> None:
    (folder / f"{day}-summary-en.md").write_text(
        f"1. [T](#item-1)\n\n## [A [b] title]({url}) ⭐️ 8.0/10\n\n[ref](https://e.com/ref)\n",
        encoding="utf-8",
    )


def kept(o, folder, *urls):
    return [str(i.url) for i in o.drop_published([item(u) for u in urls], folder, TODAY)]


def test_published_entries_are_dropped_but_references_are_not(tmp_path):
    post(tmp_path, "2026-12-23", "https://e.com/log#1-2")
    urls = ("https://e.com/log#1-2", "https://e.com/log#1-3", "https://e.com/ref")
    assert kept(orchestrator(7), tmp_path, *urls) == list(urls[1:])


def test_todays_and_old_briefings_are_ignored(tmp_path):
    post(tmp_path, "2026-12-24", "https://e.com/today")
    post(tmp_path, "2026-12-16", "https://e.com/old")
    urls = ["https://e.com/today", "https://e.com/old"]
    assert kept(orchestrator(7), tmp_path, *urls) == urls


def test_repeat_filter_is_off_by_default(tmp_path):
    post(tmp_path, "2026-12-23", "https://e.com/a")
    assert FilteringConfig().skip_published_days == 0
    assert kept(orchestrator(0), tmp_path, "https://e.com/a") == ["https://e.com/a"]


def test_merge_keeps_changelog_entries_and_hn_posts_apart():
    urls = [
        "https://e.com/log#1-2", "https://e.com/log#1-3",
        "https://news.ycombinator.com/item?id=1", "https://news.ycombinator.com/item?id=2",
        "https://www.e.com/a/?utm_source=x", "https://e.com/a",
    ]
    merged = orchestrator(0).merge_cross_source_duplicates([item(u) for u in urls])
    assert len(merged) == 5


def test_prereleases_are_dropped_and_category_is_set():
    def release(n, pre):
        return {
            "id": n, "tag_name": f"v{n}", "html_url": f"https://github.com/o/r/releases/{n}",
            "body": "", "author": {"login": "a"}, "prerelease": pre,
            "published_at": "2026-12-23T00:00:00Z",
        }

    async def fetch(**options):
        handler = lambda request: httpx.Response(200, json=[release(1, False), release(2, True)])
        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
            source = GitHubSourceConfig(type="repo_releases", owner="o", repo="r", **options)
            return await GitHubScraper([source], client).fetch(datetime(2026, 12, 1, tzinfo=timezone.utc))

    found = asyncio.run(fetch(category="c", include_prereleases=False))
    assert [(i.metadata["tag"], i.metadata["category"]) for i in found] == [("v1", "c")]
    assert len(asyncio.run(fetch())) == 2


def test_published_config_is_valid():
    path = Path(__file__).parent.parent / "data" / "config.github.json"
    config = Config.model_validate(json.loads(path.read_text(encoding="utf-8")))
    assert config.filtering.skip_published_days > 0
    assert not (config.sources.twitter and config.sources.twitter.enabled)


def test_feed_text_uses_full_content_when_summary_is_only_a_version():
    feed = feedparser.parse(
        '<rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/"><channel>'
        "<item><title>0.180.0</title><description>0.180.0</description>"
        "<content:encoded>Adds a sandbox option.</content:encoded></item>"
        "<item><title>b</title><description>Only a summary.</description></item></channel></rss>"
    )
    scraper = RSSScraper([], None)
    assert [scraper._extract_content(e) for e in feed.entries] == [
        "Adds a sandbox option.", "Only a summary.",
    ]


def test_summaries_use_the_enrichment_model(monkeypatch):
    config = Config.model_validate_json(
        Path("data/config.github.json").read_text(encoding="utf-8")
    )
    config.ai.enrichment_model = "writer"
    used = []

    class FakeStage:
        def __init__(self, client):
            pass

        async def analyze_batch(self, items):
            return items

        async def enrich_batch(self, items):
            pass

    monkeypatch.setattr("src.orchestrator.create_ai_client", lambda ai: used.append(ai.model))
    monkeypatch.setattr("src.orchestrator.ContentAnalyzer", FakeStage)
    monkeypatch.setattr("src.orchestrator.ContentEnricher", FakeStage)
    o = orchestrator(0)
    o.config = config
    items = [item("https://e.com/a")]
    asyncio.run(o._analyze_content(items))
    asyncio.run(o._enrich_important_items(items))
    assert used == ["claude-opus-5-6", "writer"]


def test_one_model_does_everything_without_enrichment_model():
    ai = Config.model_validate_json(
        Path("data/config.github.json").read_text(encoding="utf-8")
    ).ai.model_copy(update={"enrichment_model": None})
    assert ai.for_enrichment().model == ai.model


def test_search_results_without_a_full_address_are_not_citable(monkeypatch):
    class FakeSearch:
        def text(self, query, max_results):
            return [
                {"title": "Good", "href": "https://e.com/a", "body": "x"},
                {"title": "Redirect", "href": "/go/v1/abc", "body": "y"},
                {"title": "Missing", "href": None, "body": "z"},
            ]

    monkeypatch.setattr("src.ai.enricher.DDGS", FakeSearch)
    results = asyncio.run(ContentEnricher(None)._web_search("q"))
    assert [r["url"] for r in results] == ["https://e.com/a", "", ""]
    assert [r["body"] for r in results] == ["x", "y", "z"]
