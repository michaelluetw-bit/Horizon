"""Daily Trending audit and a disposable, unpublished first-pass cache."""

import hashlib
import json
import logging
from datetime import date
from pathlib import Path

from pydantic import BaseModel, ConfigDict

from .models import AIConfig, ContentAnalysis, ContentItem, SourceType

logger = logging.getLogger(__name__)
FEED = "GitHub Trending - Daily"


def trending(item: ContentItem) -> bool:
    return item.source_type == SourceType.RSS and item.metadata.get("feed_name") == FEED


def fingerprint(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()


class Record(BaseModel):
    model_config = ConfigDict(extra="forbid")
    edition: date
    analysis: ContentAnalysis


class AnalysisCache:
    """One writer per daily run. Hits never renew the original expiry."""

    def __init__(self, path: Path, edition: str, ai: AIConfig):
        self.path = path
        self.today = date.fromisoformat(edition)
        self.policy = fingerprint(ai.model_dump_json())
        self.entries: dict[str, Record] = {}
        self.keys: dict[str, str] = {}
        self.hits: set[str] = set()
        try:
            if path.stat().st_size > 2_000_000:
                raise ValueError("oversized")
            data = json.loads(path.read_bytes())
            if not isinstance(data, dict):
                raise ValueError("invalid root")
            for key, raw in data.items():
                record = Record.model_validate(raw)
                if (
                    record.analysis.score is not None
                    and 0 <= (self.today - record.edition).days < 14
                ):
                    self.entries[key] = record
        except FileNotFoundError:
            pass
        except (OSError, ValueError, RecursionError):
            self.entries.clear()
            logger.warning("Ignoring unreadable Trending analysis cache")

    def lookup(
        self, item: ContentItem, system: str, user: str
    ) -> ContentAnalysis | None:
        if (
            not trending(item)
            or item.metadata.get("merged_sources")
            or item.metadata.get("category") != "github-trending"
        ):
            return None
        key = fingerprint(json.dumps(["v1", self.policy, item.profile, system, user]))
        self.keys[item.id] = key
        if key in self.entries:
            self.hits.add(item.id)
            return self.entries[key].analysis.model_copy(deep=True)
        return None

    def remember(self, item: ContentItem, result: ContentAnalysis) -> None:
        key = self.keys.get(item.id)
        if key and result.score is not None:
            self.entries[key] = Record(
                edition=self.today, analysis=result.model_copy(deep=True)
            )

    def save(self, published: set[str]) -> None:
        for item_id in published:
            self.entries.pop(self.keys.get(item_id, ""), None)
        newest = sorted(
            self.entries.items(), key=lambda pair: pair[1].edition, reverse=True
        )[:70]
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            temp = self.path.with_suffix(".tmp")
            temp.write_text(
                json.dumps({k: v.model_dump(mode="json") for k, v in newest}),
                encoding="utf-8",
            )
            temp.replace(self.path)
        except OSError:
            logger.warning("Could not save Trending analysis cache")
