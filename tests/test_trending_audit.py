"""Offline reproduction of the Dec 25 window. Fixture keeps order, dates, titles and links."""

import asyncio
import hashlib
import json
from datetime import datetime, timedelta
from io import StringIO
from pathlib import Path
from unittest.mock import AsyncMock

import httpx
import pytest
from rich.console import Console

from src.ai.enricher import EnrichmentBatchResult
from src.automation.collection_coverage import CollectionCoverage
from src.models import Config, ContentAnalysis, ContentArtifact
from src.orchestrator import HorizonOrchestrator
from src.scrapers.rss import RSSScraper
from src.storage.manager import StorageManager
from src.trending import FEED, AnalysisCache

SNAPSHOT = Path(__file__).parent / "fixtures/trending-20261224.xml"
UNTIL = datetime.fromisoformat("2026-12-24T20:31:18+00:00")
PREVIOUS = datetime.fromisoformat("2026-12-23T20:31:21+00:00")
STAMP = datetime.fromisoformat("2026-12-24T06:57:57+00:00")


def pipeline(tmp_path):
    cfg = Config.model_validate_json(Path("data/config.github.json").read_bytes())
    cfg.ai.throttle_sec = 0
    cfg.webhook = None
    o = HorizonOrchestrator(
        cfg, StorageManager(data_dir=str(tmp_path / "data")), Console(file=StringIO())
    )
    o.coverage = CollectionCoverage(
        "2026-12-25", UNTIL, frontiers={"RSS/" + FEED: PREVIOUS}
    )
    return o


async def collect(o, xml):
    feed = next(f for f in o.config.sources.rss if f.name == FEED)
    assert "generated-feeds/daily/all.xml" in str(feed.url)

    def reply(request):
        return httpx.Response(
            200, content=xml, headers={"Age": "75", "Set-Cookie": "private"}
        )

    async with httpx.AsyncClient(transport=httpx.MockTransport(reply)) as client:
        scraper = RSSScraper([feed], client)
        result = await o._fetch_with_progress("RSS Feeds", scraper, PREVIOUS, [FEED])
        return result.items


def stages(o):
    return [
        json.loads(line.removeprefix("HORIZON_STAGE "))
        for line in o.console.file.getvalue().splitlines()
        if line.startswith("HORIZON_STAGE ")
    ]


def test_snapshot_daily_pipeline_and_next_run(tmp_path, monkeypatch, capsys):
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    path = tmp_path / "cache.json"
    monkeypatch.setenv("HORIZON_TRENDING_CACHE", str(path))
    xml = SNAPSHOT.read_bytes()
    client = AsyncMock()
    client.complete.return_value = (
        '{"score":7,"reason":"mock","summary":"mock","tags":[]}'
    )
    for day in range(2):
        o = pipeline(tmp_path)
        delta = timedelta(days=day)
        o.coverage.edition = str((UNTIL + delta + timedelta(hours=8)).date())
        o.coverage.until += delta
        o.coverage.frontiers["RSS/" + FEED] += delta
        o.ai_client = client
        o.config.digest.max_items = 1
        o.config.processing.profile_settings["tech-news"].topic_dedup = False

        async def gather(since):
            items = await collect(
                o, xml.replace(b"Thu, 24 Dec", b"Fri, 25 Dec") if day else xml
            )
            assert len(items) == 23 and all(
                i.published_at == STAMP + delta for i in items
            )
            for key in o._coverage_keys(items[0]):
                o.coverage.recent[key] = PREVIOUS
            return items

        async def enrich(items):
            assert len(items) == 1 and items[0].title == "pydantic/pydantic"
            for lang in o.config.ai.languages:
                items[0].processing.artifacts[lang] = ContentArtifact(
                    language=lang, title="mock"
                )
            return EnrichmentBatchResult(succeeded_ids=[items[0].id])

        o.fetch_all_sources = gather
        o.enrich_items = enrich
        asyncio.run(o.run(target_date=o.coverage.edition))
        records = {r["stage"]: r for r in stages(o)}
        assert [
            records[s]["trending"]
            for s in (
                "within_window",
                "after_history",
                "after_cap",
                "after_url_merge",
                "analysis",
                "after_profile",
                "after_topic",
                "before_balance",
                "selected",
                "rendered",
            )
        ] == [23, 22, 5, 5, 5, 5, 5, 5, 1, 1]
        assert sum(x["cached"] for x in records["analysis"]["candidates"]) == 4 * day
        assert client.complete.await_count == 5 + day
        assert len(json.loads(path.read_bytes())) == 4
        output = capsys.readouterr().err
        assert "private" not in output
        rss = json.loads(
            next(s for s in output.splitlines() if s.startswith("HORIZON_RSS "))[12:]
        )
        assert rss["raw"] == rss["fallback"] == rss["parsed"] == 23
        assert rss["age"] == "75"
        if not day:
            assert rss["sha256"] == hashlib.sha256(xml).hexdigest()


@pytest.mark.parametrize(
    "stamp,stale,late",
    [
        (b"Wed, 23 Dec 2026 06:57:57", 23, 0),
        (b"Thu, 24 Dec 2026 20:31:18", 0, 23),
    ],
)
def test_window_diagnostics(tmp_path, capsys, stamp, stale, late):
    o = pipeline(tmp_path)
    xml = SNAPSHOT.read_bytes().replace(b"Thu, 24 Dec 2026 06:57:57", stamp)
    assert asyncio.run(collect(o, xml)) == []
    assert stages(o)[0]["at_or_after_cutoff"] == late
    assert (
        json.loads(capsys.readouterr().err.split("HORIZON_RSS ")[1])["stale"] == stale
    )


def test_cache_scope_expiry_and_failures(tmp_path):
    o = pipeline(tmp_path)
    item = asyncio.run(collect(o, SNAPSHOT.read_bytes()))[0]
    path = tmp_path / "cache.json"
    path.write_bytes(b"broken")
    ai = o.config.ai
    cache = AnalysisCache(path, "2026-12-25", ai)
    assert cache.lookup(item, "policy", "content") is None
    cache.remember(item, ContentAnalysis(reason="error", summary="error"))
    assert not cache.entries
    cache.remember(item, ContentAnalysis(score=0, reason="ok", summary="ok"))
    cache.save(set())
    warm = AnalysisCache(path, "2027-01-07", ai)
    assert warm.lookup(item, "policy", "content").score == 0
    assert warm.lookup(item, "policy", "edited") is None
    assert warm.lookup(item, "updated", "content") is None
    assert not AnalysisCache(path, "2027-01-08", ai).entries
    assert not AnalysisCache(path, "2026-12-24", ai).entries
    ai.model = "changed"
    assert (
        AnalysisCache(path, "2026-12-26", ai).lookup(item, "policy", "content") is None
    )
    item.metadata["merged_sources"] = ["rss", "telegram"]
    assert warm.lookup(item, "policy", "content") is None
    item.metadata = {"feed_name": "other"}
    assert warm.lookup(item, "policy", "content") is None


def test_actual_window_no_history_and_failed_response(tmp_path):
    o = pipeline(tmp_path)
    items = asyncio.run(collect(o, SNAPSHOT.read_bytes()))
    assert len(items) == 23
    kept = o.limit_feed_items(items)
    assert kept == items[:5]
    assert len(o.merge_cross_source_duplicates(kept)) == 5
    o._analysis_cache = AnalysisCache(
        tmp_path / "cache", o.coverage.edition, o.config.ai
    )
    o.ai_client = AsyncMock()
    o.ai_client.complete.return_value = "invalid"
    result = asyncio.run(o.analyze_items(kept[:1]))
    assert o.ai_client.complete.await_count == 2
    assert result[0].processing.analysis.score is None
    assert not o._analysis_cache.entries


def test_cache_workflow_is_disposable():
    workflow = Path(".github/workflows/horizon_daily.yml").read_text(encoding="utf-8")
    assert workflow.index("actions/cache/restore@") < workflow.index(
        "uv run horizon --target-date"
    )
    assert workflow.index("Validate four canonical outputs") < workflow.index(
        "actions/cache/save@"
    )
    assert workflow.count("${{ runner.temp }}/trending-analysis.json") == 3
    assert (
        workflow.count(
            "key: horizon-trending-v1-${{ github.run_id }}-${{ github.run_attempt }}"
        )
        == 2
    )
