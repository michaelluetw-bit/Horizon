"""Durable daily collection coverage, advanced only with canonical artifacts."""

from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

from .horizon_daily_gate import COMPLETE, inspect_git_ref

_MARKER = "horizon-collection-v1:"
_HASH = re.compile(r"[a-f0-9]{64}")
_RECENT = timedelta(days=14)
_OVERLAP = timedelta(minutes=10)
_BOOTSTRAP = timedelta(hours=48)
_STATUSES = {"success", "empty", "partial_failure", "failure"}


def utc_stamp(value: str) -> datetime:
    stamp = datetime.fromisoformat(value)
    if stamp.tzinfo is None or stamp.utcoffset() != timedelta(0):
        raise ValueError("Horizon coverage timestamps must be in UTC")
    return stamp


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=repo, check=True, capture_output=True, encoding="utf-8",
    ).stdout


def identity_hash(value: object) -> str:
    return sha256(json.dumps(value, ensure_ascii=False).encode("utf-8")).hexdigest()


@dataclass
class CollectionCoverage:
    edition: str
    until: datetime
    frontiers: dict[str, datetime] = field(default_factory=dict)
    retry_floors: dict[str, datetime] = field(default_factory=dict)
    recent: dict[str, datetime] = field(default_factory=dict)
    source_windows: dict[str, dict[str, str]] = field(default_factory=dict)

    @classmethod
    def from_main(
        cls, repo: Path, edition: str, ref: str, *, now: datetime | None = None,
    ) -> "CollectionCoverage":
        until = (now or datetime.now(timezone.utc)).replace(microsecond=0)
        target = date.fromisoformat(edition)
        # Pin the snapshot, so concurrent updates cannot mix receipts and artifacts.
        commit = _git(repo, "rev-parse", "--verify", f"{ref}^{{commit}}").strip()
        paths = _git(repo, "ls-tree", "--name-only", "-r", commit, "data/summaries").splitlines()
        prior = []
        for path in paths:
            match = re.fullmatch(r"data/summaries/horizon-(\d{4}-\d{2}-\d{2})-zh\.md", path)
            if match and date.fromisoformat(match[1]) < target:
                prior.append((match[1], path))
        coverage = cls(edition, until)
        for previous, path in sorted(prior, reverse=True)[:14]:
            lines = [
                line for line in _git(repo, "show", f"{commit}:{path}").splitlines()
                if line.startswith(f"<!-- {_MARKER}")
            ]
            if not lines:
                continue
            if len(lines) != 1 or not lines[0].endswith(" -->"):
                raise ValueError("Duplicate or malformed Horizon coverage receipt")
            if inspect_git_ref(repo, commit, previous).status != COMPLETE:
                raise ValueError("Coverage receipt is not backed by a complete canonical edition")
            receipt = json.loads(lines[0][len(f"<!-- {_MARKER} "):-4])
            previous_until = utc_stamp(receipt["until"])
            if receipt["edition"] != previous or previous_until > until:
                raise ValueError("Horizon coverage receipt edition/cutoff mismatch")
            frontiers = {key: utc_stamp(value) for key, value in receipt["frontiers"].items()}
            if any(value > previous_until for value in frontiers.values()):
                raise ValueError("Horizon coverage frontier exceeds the prior cutoff")
            retry_floors = {
                key: utc_stamp(value) for key, value in receipt["retry_floors"].items()
            }
            if frontiers.keys() & retry_floors.keys() or any(
                value >= previous_until for value in retry_floors.values()
            ):
                raise ValueError("Invalid Horizon failed-source retry floor")
            recent = {key: utc_stamp(value) for key, value in receipt["recent"].items()}
            if any(not _HASH.fullmatch(key) or ts > previous_until for key, ts in recent.items()):
                raise ValueError("Invalid Horizon cross-edition dedupe receipt")
            coverage.frontiers = frontiers
            coverage.retry_floors = retry_floors
            coverage.recent = {key: ts for key, ts in recent.items() if ts >= until - _RECENT}
            break
        return coverage

    def since(self, source: str) -> datetime:
        if source in self.frontiers:
            return self.frontiers[source] - _OVERLAP
        return self.retry_floors.get(source, self.until - _BOOTSTRAP)

    def observe(self, source: str, status: str) -> None:
        if status not in _STATUSES or source in self.source_windows:
            raise ValueError("Unexpected or duplicate Horizon source outcome")
        lower = self.since(source)
        prior = self.frontiers.get(source)
        if status in {"success", "empty"}:
            self.frontiers[source] = self.until
            self.retry_floors.pop(source, None)
        elif prior is None:
            self.retry_floors[source] = lower
        next_cutoff = self.frontiers.get(source)
        self.source_windows[source] = {
            "status": status,
            "since": lower.isoformat(),
            "until": self.until.isoformat(),
            "previous_cutoff": prior.isoformat() if prior else "bootstrap",
            "next_cutoff": next_cutoff.isoformat() if next_cutoff else "none",
            "retry_floor": self.retry_floors[source].isoformat() if source in self.retry_floors else "none",
        }

    def receipt(self) -> str:
        if not self.source_windows:
            raise ValueError("No collection outcomes to record")
        data = {
            "edition": self.edition,
            "until": self.until.isoformat(),
            "frontiers": {key: ts.isoformat() for key, ts in self.frontiers.items()},
            "retry_floors": {key: ts.isoformat() for key, ts in self.retry_floors.items()},
            "recent": {key: ts.isoformat() for key, ts in self.recent.items()},
            "source_windows": self.source_windows,
        }
        # Escape markup-significant characters, including consecutive comment dashes.
        body = json.dumps(data, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
        for char, escape in (("<", r"\u003c"), (">", r"\u003e"), ("-", r"\u002d")):
            body = body.replace(char, escape)
        return f"\n\n<!-- {_MARKER} {body} -->\n"
