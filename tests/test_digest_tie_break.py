"""Equal scores go to the source with the fewest selected items so far."""

from datetime import datetime, timezone

from src.models import (
    CategoryGroupConfig,
    ClassificationResult,
    ContentAnalysis,
    ContentItem,
    DigestConfig,
    ProcessingResult,
    SourceType,
)
from src.processing.filtering import apply_balanced_digest

HN = SourceType.HACKERNEWS
RSS = SourceType.RSS
TELEGRAM = SourceType.TELEGRAM


def make_item(
    item_id: str,
    score: float | None,
    source: SourceType,
    *,
    feed: str | None = None,
    category: str | None = None,
) -> ContentItem:
    metadata = {"feed_name": feed, "category": category}
    return ContentItem(
        id=item_id,
        source_type=source,
        title=item_id,
        url=f"https://example.com/{item_id}",
        # Hacker News authors differ on every story; they are not separate sources.
        author=f"author-of-{item_id}",
        published_at=datetime(2026, 12, 26, tzinfo=timezone.utc),
        metadata={key: value for key, value in metadata.items() if value is not None},
        processing=ProcessingResult(
            classification=ClassificationResult(profile="tech-news", method="source_override"),
            analysis=ContentAnalysis(score=score, reason="test", summary=item_id),
        ),
    )


def select(items: list[ContentItem], digest: DigestConfig) -> list[str]:
    return [item.id for item in apply_balanced_digest(items, digest).items]


def edition_of_2026_12_27(telegram_ties: int) -> list[ContentItem]:
    """Scores known from that run's log and issue, in fetch order.

    The log does not say how many Telegram items also scored 6.0.
    """
    return [
        make_item("hn-7", 7.0, HN),
        *(make_item(f"hn-6{letter}", 6.0, HN) for letter in "abcd"),
        make_item("simon-6", 6.0, RSS, feed="Simon Willison"),
        make_item("dsh-Go", 5.0, RSS, feed="GitHub Trending - Daily"),
        make_item("demolab", 6.0, RSS, feed="GitHub Trending - Daily"),
        make_item("open-code-review", 6.0, RSS, feed="GitHub Trending - Daily"),
        *(make_item(f"tg-7{letter}", 7.0, TELEGRAM) for letter in "abcd"),
        *(make_item(f"tg-6-{number}", 6.0, TELEGRAM) for number in range(telegram_ties)),
    ]


def test_ties_go_to_the_least_represented_source_whatever_telegram_scored() -> None:
    for telegram_ties in (0, 14):
        selected = select(edition_of_2026_12_27(telegram_ties), DigestConfig(max_items=10))

        assert selected[:5] == ["hn-7", "tg-7a", "tg-7b", "tg-7c", "tg-7d"]
        assert selected[5:] == ["simon-6", "demolab", "hn-6a", "open-code-review", "hn-6b"]


def test_an_unrepresented_source_never_beats_a_higher_score() -> None:
    items = [
        make_item("rss-low", 6.9, RSS, feed="blog"),
        *(make_item(f"hn-{number}", 7.0, HN) for number in range(3)),
    ]

    assert select(items, DigestConfig(max_items=3)) == ["hn-0", "hn-1", "hn-2"]


def test_equally_represented_sources_take_turns_in_input_order() -> None:
    items = [
        *(make_item(f"hn-{number}", 7.0, HN) for number in range(3)),
        *(make_item(f"tg-{number}", 7.0, TELEGRAM) for number in range(3)),
    ]

    assert select(items, DigestConfig(max_items=4)) == ["hn-0", "tg-0", "hn-1", "tg-1"]


def test_items_dropped_by_a_group_limit_do_not_count_for_their_source() -> None:
    digest = DigestConfig(
        max_items=3,
        category_groups={"ai": CategoryGroupConfig(limit=1, categories=["ai"])},
    )
    items = [
        make_item("tg-top", 9.0, TELEGRAM, category="ai"),
        make_item("hn-over-limit-1", 8.0, HN, category="ai"),
        make_item("hn-over-limit-2", 8.0, HN, category="ai"),
        make_item("tg-tie", 7.0, TELEGRAM),
        make_item("hn-tie", 7.0, HN),
    ]

    assert select(items, digest) == ["tg-top", "hn-tie", "tg-tie"]


def test_unscored_items_still_rank_below_a_zero_score() -> None:
    items = [make_item("unscored", None, RSS, feed="blog"), make_item("zero", 0.0, HN)]

    assert select(items, DigestConfig(max_items=2)) == ["zero", "unscored"]
