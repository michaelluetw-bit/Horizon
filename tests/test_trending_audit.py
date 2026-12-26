"""Offline reproduction of the Dec 25 window. Fixture keeps order, dates, titles and links."""

import asyncio
import hashlib
import json
from datetime import datetime
from io import StringIO
from pathlib import Path
from unittest.mock import AsyncMock

import feedparser
import httpx
import pytest
from rich.console import Console

from src.ai.enricher import EnrichmentBatchResult
from src.automation.collection_coverage import CollectionCoverage
from src.models import Config, ContentArtifact
from src.orchestrator import HorizonOrchestrator
from src.scrapers.rss import RSSScraper
from src.storage.manager import StorageManager

FEED = "GitHub Trending - Daily"
SNAPSHOT = Path(__file__).parent / "fixtures/trending-20261224.xml"
UNTIL = datetime.fromisoformat("2026-12-24T20:31:18+00:00")
PREVIOUS = datetime.fromisoformat("2026-12-23T20:31:21+00:00")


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


def run_daily(o, monkeypatch, xml, scores):
    """Run the whole daily pipeline on ``xml``; the AI answers from ``scores``."""
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    o.config.processing.profile_settings["tech-news"].topic_dedup = False

    async def complete(system, user, **kwargs):
        score = next(score for title, score in scores.items() if title in user)
        return json.dumps({"score": score, "reason": "r", "summary": "s", "tags": []})

    async def gather(since):
        items = await collect(o, xml)
        if items:  # The first entry was already published.
            for key in o._coverage_keys(items[0]):
                o.coverage.recent[key] = PREVIOUS
        return items

    async def enrich(items):
        for item in items:
            for lang in o.config.ai.languages:
                item.processing.artifacts[lang] = ContentArtifact(
                    language=lang, title="mock"
                )
        return EnrichmentBatchResult(succeeded_ids=[item.id for item in items])

    o.ai_client = AsyncMock()
    o.ai_client.complete.side_effect = complete
    o.fetch_all_sources = gather
    o.enrich_items = enrich
    asyncio.run(o.run(target_date=o.coverage.edition))
    return {record["stage"]: record for record in stages(o)}


def titles(record):
    return [row["title"] for row in record["candidates"]]


def test_daily_log_explains_each_ranking_entry(tmp_path, monkeypatch, capsys):
    xml = SNAPSHOT.read_bytes()
    o = pipeline(tmp_path)
    o.config.digest.max_items = 2
    o.config.processing.profile_settings["tech-news"].threshold = 5
    # Entries 2 to 6 of the feed: the first is already published, five are kept.
    names = [e.title for e in feedparser.parse(xml).entries][1:6]
    scores = dict(zip(names, (9, 6.5, 8, 7, 1)))

    records = run_daily(o, monkeypatch, xml, scores)

    counts = {stage: record["trending"] for stage, record in records.items()}
    assert counts == {
        "rss_before_upper_bound": 23,
        "within_window": 23,
        "after_history": 22,
        "after_cap": 5,
        "after_url_merge": 5,
        "analysis": 5,
        "after_profile": 4,
        "after_topic": 4,
        "before_balance": 4,
        "selected": 2,
        "rendered": 2,
    }
    assert records["after_cap"]["limits"] == {FEED: 5}
    # Every entry is named with its score, next to the score needed to get in.
    assert {
        row["title"]: row["score"] for row in records["analysis"]["candidates"]
    } == scores
    assert titles(records["selected"]) == [names[0], names[2]]
    assert records["selected"]["lowest_score"] == 8
    assert all("score" not in row for row in records["selected"]["candidates"])

    output = capsys.readouterr().err
    assert "private" not in output
    rss = json.loads(
        next(s for s in output.splitlines() if s.startswith("HORIZON_RSS "))[12:]
    )
    assert rss["raw"] == rss["fallback"] == rss["parsed"] == 23
    assert rss["age"] == "75"
    assert rss["sha256"] == hashlib.sha256(xml).hexdigest()


def test_only_ranking_entries_are_named(tmp_path):
    o = pipeline(tmp_path)
    ranked, other = asyncio.run(collect(o, SNAPSHOT.read_bytes()))[:2]
    other.metadata["feed_name"] = "Another feed"
    o._audit("within_window", [ranked, other])
    record = stages(o)[-1]
    assert record["sources"] == {f"rss/{FEED}": 1, "rss/Another feed": 1}
    assert titles(record) == [ranked.title]


def test_unscored_entry_is_logged_without_a_score(tmp_path):
    o = pipeline(tmp_path)
    kept = asyncio.run(collect(o, SNAPSHOT.read_bytes()))[:1]
    o.ai_client = AsyncMock()
    o.ai_client.complete.return_value = "invalid"
    o._audit("analysis", asyncio.run(o.analyze_items(kept)))
    assert stages(o)[-1]["candidates"] == [{"title": kept[0].title, "score": None}]


def test_audit_follows_the_config_and_only_the_daily_run(tmp_path):
    o = pipeline(tmp_path)
    feed = next(f for f in o.config.sources.rss if f.name == FEED)
    items = asyncio.run(collect(o, SNAPSHOT.read_bytes()))[:3]
    feed.name = "Renamed"
    for item in items:
        item.metadata["feed_name"] = "Renamed"
    o._audit("within_window", items)
    assert stages(o)[-1]["trending"] == 3

    before = len(stages(o))
    o.coverage = None
    o._audit("within_window", items)
    assert len(stages(o)) == before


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
