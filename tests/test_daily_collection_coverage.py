import asyncio
from datetime import datetime, timedelta, timezone
from io import StringIO
from pathlib import Path
import subprocess
from types import SimpleNamespace

import pytest
from rich.console import Console

from src.ai.enricher import EnrichmentBatchResult
from src.automation.collection_coverage import CollectionCoverage
from src.automation.horizon_daily_gate import COMPLETE, inspect_canonical_set
from src.models import AIConfig, Config, ContentArtifact, ContentItem, SourcesConfig, SourceType
from src.orchestrator import HorizonOrchestrator
from src.scrapers.base import FetchResult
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
