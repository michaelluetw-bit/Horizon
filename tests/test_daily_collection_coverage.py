import asyncio
from datetime import datetime, timedelta, timezone
from io import StringIO
from pathlib import Path
import subprocess
from types import SimpleNamespace

import httpx
import pytest
from rich.console import Console

from src.ai.enricher import EnrichmentBatchResult
from src.automation.collection_coverage import CollectionCoverage
from src.automation.horizon_daily_gate import COMPLETE, inspect_canonical_set
from src.models import (
    AIConfig, Config, ContentArtifact, ContentItem, GitHubSourceConfig,
    RSSSourceConfig, SourcesConfig, SourceType,
)
from src.orchestrator import HorizonOrchestrator
from src.scrapers.base import FetchResult
from src.scrapers.github import GitHubScraper
from src.scrapers.rss import RSSScraper
from src.storage.manager import StorageManager

FIRST = datetime(2026, 12, 2, 16, 6, 11, tzinfo=timezone.utc)
SECOND = datetime(2026, 12, 3, 20, 31, 17, tzinfo=timezone.utc)


def git(root: Path, *args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=root, check=True, capture_output=True, text=True,
    ).stdout


def commit(root: Path) -> None:
    git(root, "add", ".")
    git(root, "-c", "user.name=Test", "-c", "user.email=test@example.com",
        "commit", "--allow-empty", "-m", "fixture")


def article(name: str, stamp: datetime, *, url: str | None = None, feed="working") -> ContentItem:
    return ContentItem(
        id=name, title=name, source_type=SourceType.RSS,
        url=url or f"https://example.test/{name}", published_at=stamp,
        metadata={"feed_name": feed},
        processing={
            "classification": {"profile": "tech-news", "method": "source_override"},
            "analysis": {"score": 9, "reason": "test", "summary": name},
            "artifacts": {lang: ContentArtifact(language=lang, title=name) for lang in ("zh", "en")},
        },
    )


def test_daily_resume_closes_gap_and_dedupes_prior_edition(tmp_path, monkeypatch):
    git(tmp_path, "init", "-b", "main")
    commit(tmp_path)
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    config = Config(sources=SourcesConfig(), ai=AIConfig(provider="openai", model="test", api_key_env="TEST_API_KEY", languages=["zh", "en"]))
    delivered = []
    seen_lowers = []
    old = article("first", FIRST - timedelta(minutes=2))
    duplicate = article("different-id", FIRST - timedelta(minutes=2),
                        url=str(old.url) + "?utm_source=syndication")
    gap = article("gap-release", FIRST + timedelta(hours=4, minutes=3))
    boundary = article("at-cutoff", SECOND)
    future = article("future", SECOND + timedelta(minutes=1))
    stale = article("too-old", FIRST - timedelta(hours=5))
    result_items = [[old], [stale, duplicate, gap, boundary, future]]

    class FakeRSS:
        async def fetch(self, since, *, since_by_feed):
            seen_lowers.append(since_by_feed)
            return FetchResult(items=result_items.pop(0), successful=1, failures={"broken": "403"})

    for edition, now in [("2026-12-03", FIRST), ("2026-12-04", SECOND)]:
        o = HorizonOrchestrator(
            config, StorageManager(data_dir=str(tmp_path / "data")),
            console=Console(file=StringIO()),
        )
        o.coverage = CollectionCoverage.from_main(tmp_path, edition, "main", now=now)

        async def gather(since):
            result = await o._fetch_with_progress("RSS Feeds", FakeRSS(), since, ["working", "broken"])
            o.last_fetch_report = SimpleNamespace(all_failed=False, status="partial_failure")
            return result.items

        async def analyze(items):
            delivered.append([i.id for i in items])
            return items

        async def select(items):
            return SimpleNamespace(items=items)

        async def enrich(items):
            return EnrichmentBatchResult(succeeded_ids=[i.id for i in items])

        monkeypatch.setattr(o, "fetch_all_sources", gather)
        monkeypatch.setattr(o, "analyze_items", analyze)
        monkeypatch.setattr(o, "select_digest_items", select)
        monkeypatch.setattr(o, "enrich_items", enrich)
        asyncio.run(o.run(target_date=edition))
        assert "HORIZON_COLLECTION_COVERAGE" in o.console.file.getvalue()
        assert inspect_canonical_set(tmp_path, edition).status == COMPLETE
        commit(tmp_path)

    assert seen_lowers[1]["working"] == FIRST - timedelta(minutes=10)
    assert seen_lowers[1]["broken"] == seen_lowers[0]["broken"]
    assert delivered == [["first"], ["gap-release"]]
    next_state = CollectionCoverage.from_main(
        tmp_path, "2026-12-05", "main", now=SECOND + timedelta(days=1),
    )
    assert next_state.frontiers == {"RSS/working": SECOND}
    assert next_state.retry_floors == {"RSS/broken": seen_lowers[0]["broken"]}


def test_recovery_uses_last_success_not_last_partial_attempt():
    state = CollectionCoverage("2026-12-04", SECOND, frontiers={"GitHub": FIRST})
    state.observe("GitHub", "partial_failure")
    assert state.frontiers["GitHub"] == FIRST
    assert state.source_windows["GitHub"]["next_cutoff"] == FIRST.isoformat()
    assert state.since("GitHub") == FIRST - timedelta(minutes=10)


def test_unmerged_receipt_is_never_read_and_incomplete_receipt_fails_closed(tmp_path):
    git(tmp_path, "init", "-b", "main")
    commit(tmp_path)
    past = CollectionCoverage("2026-12-03", FIRST)
    past.observe("Github", "success")
    zh = tmp_path / "data" / "summaries" / "horizon-2026-12-03-zh.md"
    zh.parent.mkdir(parents=True)
    zh.write_text("# Horizon 每日快遞 - 2026-12-03\n" + past.receipt(), encoding="utf-8")
    assert not CollectionCoverage.from_main(tmp_path, "2026-12-04", "main", now=SECOND).frontiers
    commit(tmp_path)
    with pytest.raises(ValueError, match="complete canonical edition"):
        CollectionCoverage.from_main(tmp_path, "2026-12-04", "main", now=SECOND)


def test_successful_empty_run_advances_coverage_without_model(tmp_path, monkeypatch):
    o = HorizonOrchestrator(
        Config(sources=SourcesConfig(), ai=AIConfig(provider="openai", model="test", api_key_env="TEST_API_KEY", languages=["zh", "en"])),
        StorageManager(data_dir=str(tmp_path / "data")),
        console=Console(file=StringIO()),
    )
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    o.coverage = CollectionCoverage("2026-12-04", SECOND)

    async def fetch(since):
        o.coverage.observe("RSS", "empty")
        return []

    async def forbidden(*args):
        pytest.fail("empty inputs must not call the model")

    monkeypatch.setattr(o, "fetch_all_sources", fetch)
    monkeypatch.setattr(o, "analyze_items", forbidden)
    asyncio.run(o.run(target_date="2026-12-04"))
    assert o.coverage.frontiers["RSS"] == SECOND
    assert inspect_canonical_set(tmp_path, "2026-12-04").status == COMPLETE


def test_rss_entry_failure_only_holds_its_own_checkpoint(tmp_path):
    sources = [
        RSSSourceConfig(name=name, url=f"https://feeds.example.test/{path}")
        for name, path in [("Author / Blog", "broken"), ("working", "working"), ("empty", "empty")]
    ]

    def rss_item(title, link):
        return (
            f"<item><title>{title}</title><link>{link}</link>"
            f"<guid>{title}</guid><pubDate>Thu, 03 Dec 2026 20:00:00 GMT</pubDate></item>"
        )

    def response(request):
        path = request.url.path.lstrip("/")
        items = {
            "broken": rss_item("good", "https://example.test/good") + rss_item("bad", "javascript:bad"),
            "working": rss_item("other", "https://example.test/other"),
            "empty": "",
        }
        return httpx.Response(
            200, headers={"Content-Type": "application/rss+xml"},
            text=f'<rss version="2.0"><channel><title>{path}</title>{items[path]}</channel></rss>',
        )

    o = HorizonOrchestrator(
        Config(sources=SourcesConfig(), ai=AIConfig(provider="openai", model="test", api_key_env="TEST_API_KEY")),
        StorageManager(data_dir=str(tmp_path / "data")), console=Console(file=StringIO()),
    )
    o.coverage = CollectionCoverage(
        "2026-12-04", SECOND, frontiers={f"RSS/{source.name}": FIRST for source in sources},
    )

    async def fetch():
        async with httpx.AsyncClient(transport=httpx.MockTransport(response)) as client:
            return await o._fetch_with_progress(
                "RSS Feeds", RSSScraper(sources, client), FIRST, [source.name for source in sources],
            )

    result = asyncio.run(fetch())
    assert result.status == "partial_failure"
    assert set(result.failures) == {"Author / Blog/entry:2"}
    assert [i.title for i in result.items] == ["good", "other"]
    assert o.coverage.frontiers == {
        "RSS/Author / Blog": FIRST, "RSS/working": SECOND, "RSS/empty": SECOND,
    }
    assert o.coverage.source_windows["RSS/empty"]["status"] == "empty"


def test_snapshot_source_is_eligible_despite_collection_timestamp(tmp_path):
    snapshot_time = SECOND + timedelta(seconds=3)
    snapshot_item = article("snapshot-item", snapshot_time)

    class FakeSnapshotScraper:
        async def fetch(self, since):
            return FetchResult(items=[snapshot_item], successful=1)

    config = Config(
        sources=SourcesConfig(),
        ai=AIConfig(provider="openai", model="test", api_key_env="TEST_API_KEY"),
    )
    o = HorizonOrchestrator(config, StorageManager(data_dir=str(tmp_path / "data")), console=Console(file=StringIO()))
    o.coverage = CollectionCoverage("2026-12-04", SECOND)

    result = asyncio.run(o._fetch_with_progress("Snapshot Source", FakeSnapshotScraper(), FIRST, snapshot=True))
    assert len(result.items) == 1
    assert result.items[0].published_at == snapshot_time
    assert o.coverage.frontiers["Snapshot Source"] == SECOND
    assert o.coverage.source_windows["Snapshot Source"]["status"] == "success"
    assert o.coverage.source_windows["Snapshot Source"]["mode"] == "snapshot"


def test_github_same_repo_distinct_events_survive_across_and_within_editions(tmp_path, monkeypatch):
    git(tmp_path, "init", "-b", "main")
    commit(tmp_path)
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    config = Config(sources=SourcesConfig(), ai=AIConfig(
        provider="openai", model="test", api_key_env="TEST_API_KEY", languages=["zh", "en"],
    ))
    source = GitHubSourceConfig(type="user_events", username="example", profile="tech-news")
    scraper = GitHubScraper([source], None)

    def event(event_id, kind, stamp):
        item = scraper._parse_event({
            "id": event_id, "type": kind, "created_at": stamp.isoformat(),
            "repo": {"name": "example/repo"}, "payload": {},
        }, source)
        assert item is not None
        return item.model_copy(update={"processing": article(event_id, stamp).processing})

    created = event("1", "CreateEvent", FIRST - timedelta(minutes=2))
    pushed = event("2", "PushEvent", SECOND - timedelta(minutes=3))
    pushed_again = event("3", "PushEvent", SECOND - timedelta(minutes=1))
    assert created.url == pushed.url == pushed_again.url
    analyzed = []

    for edition, cutoff, items in [
        ("2026-12-03", FIRST, [created]),
        ("2026-12-04", SECOND, [created, pushed, pushed_again, pushed]),
    ]:
        o = HorizonOrchestrator(
            config, StorageManager(data_dir=str(tmp_path / "data")), console=Console(file=StringIO()),
        )
        o.coverage = CollectionCoverage.from_main(tmp_path, edition, "main", now=cutoff)

        async def fetch(since):
            o.coverage.observe("GitHub", "success")
            return items

        async def analyze(items):
            analyzed.append([item.id for item in items])
            return items

        async def select(items):
            return SimpleNamespace(items=items)

        async def enrich(items):
            return EnrichmentBatchResult(succeeded_ids=[item.id for item in items])

        monkeypatch.setattr(o, "fetch_all_sources", fetch)
        monkeypatch.setattr(o, "analyze_items", analyze)
        monkeypatch.setattr(o, "select_digest_items", select)
        monkeypatch.setattr(o, "enrich_items", enrich)
        asyncio.run(o.run(target_date=edition))
        assert inspect_canonical_set(tmp_path, edition).status == COMPLETE
        commit(tmp_path)

    assert analyzed == [[created.id], [pushed.id, pushed_again.id]]


def test_ranking_entries_enter_the_window_but_published_ones_do_not_repeat(tmp_path):
    """An undated ranking repeats daily; only repos not yet published stay eligible."""
    source = RSSSourceConfig(
        name="Ranking", url="https://feeds.example.test/ranking.xml",
        use_feed_date_for_undated=True,
    )

    def response(request):
        return httpx.Response(
            200, headers={"Content-Type": "application/rss+xml"},
            text='<rss version="2.0"><channel><title>Ranking</title>'
                 "<pubDate>Thu, 03 Dec 2026 06:46:52 GMT</pubDate>"
                 "<item><title>seen</title><link>https://github.com/owner/seen</link></item>"
                 "<item><title>new</title><link>https://github.com/owner/new</link></item>"
                 "</channel></rss>",
        )

    o = HorizonOrchestrator(
        Config(
            sources=SourcesConfig(rss=[source]),
            ai=AIConfig(provider="openai", model="test", api_key_env="TEST_API_KEY"),
        ),
        StorageManager(data_dir=str(tmp_path / "data")), console=Console(file=StringIO()),
    )
    published = article("yesterday", FIRST, url="https://github.com/owner/seen")
    o.coverage = CollectionCoverage(
        "2026-12-04", SECOND, frontiers={"RSS/Ranking": FIRST},
        recent={key: FIRST for key in o._coverage_keys(published)},
    )

    async def fetch():
        async with httpx.AsyncClient(transport=httpx.MockTransport(response)) as client:
            return await o._fetch_with_progress(
                "RSS Feeds", RSSScraper([source], client), FIRST, ["Ranking"],
            )

    items = asyncio.run(fetch()).items
    # Dated by the feed, so entries fall before the exclusive cutoff.
    assert [item.title for item in items] == ["seen", "new"]
    assert o.coverage.source_windows["RSS/Ranking"]["status"] == "success"
    # The same filter that run() applies before analysis.
    eligible = [
        item.title for item in items
        if not o._coverage_keys(item) & o.coverage.recent.keys()
    ]
    assert eligible == ["new"]


def test_feed_limit_counts_only_entries_not_yet_published(tmp_path, monkeypatch):
    """Published repos at the top of a ranking must not use up the daily places."""
    git(tmp_path, "init", "-b", "main")
    commit(tmp_path)
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    ranking = [article(f"repo-{n}", FIRST, feed="Ranking") for n in range(1, 13)]
    other = [article(f"post-{n}", FIRST, feed="Blog") for n in range(1, 8)]
    config = Config(
        sources=SourcesConfig(rss=[
            RSSSourceConfig(name="Ranking", url="https://feeds.example.test/r.xml", max_items_per_run=5),
            RSSSourceConfig(name="Blog", url="https://feeds.example.test/b.xml"),
        ]),
        ai=AIConfig(provider="openai", model="test", api_key_env="TEST_API_KEY", languages=["zh", "en"]),
    )
    o = HorizonOrchestrator(
        config, StorageManager(data_dir=str(tmp_path / "data")), console=Console(file=StringIO()),
    )
    o.coverage = CollectionCoverage.from_main(tmp_path, "2026-12-04", "main", now=SECOND)
    # The five highest-ranked repos were already published.
    o.coverage.recent = {
        key: FIRST for item in ranking[:5] for key in o._coverage_keys(item)
    }
    analyzed = []

    async def gather(since):
        o.coverage.observe("RSS/Ranking", "success")
        return [*ranking, *other]

    async def analyze(items):
        analyzed.extend(item.id for item in items)
        return items

    async def select(items):
        return SimpleNamespace(items=items)

    async def enrich(items):
        return EnrichmentBatchResult(succeeded_ids=[item.id for item in items])

    monkeypatch.setattr(o, "fetch_all_sources", gather)
    monkeypatch.setattr(o, "analyze_items", analyze)
    monkeypatch.setattr(o, "select_digest_items", select)
    monkeypatch.setattr(o, "enrich_items", enrich)
    asyncio.run(o.run(target_date="2026-12-04"))

    assert [i for i in analyzed if i.startswith("repo-")] == [f"repo-{n}" for n in range(6, 11)]
    assert [i for i in analyzed if i.startswith("post-")] == [f"post-{n}" for n in range(1, 8)]
    assert "Limited Ranking to 5 of 7 new items" in o.console.file.getvalue()


def test_feed_limit_must_be_positive():
    with pytest.raises(ValueError):
        RSSSourceConfig(name="Ranking", url="https://feeds.example.test/r.xml", max_items_per_run=0)
