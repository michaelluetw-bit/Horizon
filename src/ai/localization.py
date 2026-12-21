"""Deterministic normalization for localized AI output."""

from opencc import OpenCC


_SIMPLIFIED_TO_TRADITIONAL = OpenCC("s2twp")


def normalize_language(text: str, language: str) -> str:
    """Normalize generated text to the script implied by its language tag."""
    if language.lower() == "zh":
        return _SIMPLIFIED_TO_TRADITIONAL.convert(text)
    return text


# Fixed UI strings per language tag. Unknown tags fall back to English;
# only AI-generated content follows arbitrary language tags.
LABELS = {
    "en": {
        "header": "Horizon Daily",
        "source": "Source",
        "background": "Background",
        "discussion": "Discussion",
        "references": "References",
        "tags": "Tags",
        "selected_items": "From {total} items, {selected} important content pieces were selected",
        "overview_selected": "Selected {selected} important items from {total} fetched items.",
        "overview_details": "Details will be sent item by item so you can read only the topics you care about.",
        "item_position": "Item {index}/{total}",
        "published_at": "{dt:%b} {dt.day}, {dt:%H:%M}",
        "collapsible_empty": "Analyzed {total} items, but none met the importance threshold.",
        "collapsible_details": "Expand the panels below to read the full briefing inside Feishu/Lark.",
        "title_daily": "Horizon {date} Daily",
        "title_overview": "Horizon {date} Overview",
        "title_collapsible": "Horizon {date} Collapsible Daily",
        "wechat_budget_footer": "Reply to the bot to renew the WeChat reply budget.",
        "wechat_test_message": "# Horizon WeChat test\n\nThis is a test message.",
        "empty_analyzed": "Analyzed {total} items, but none met the importance threshold.",
        "empty_body": (
            "No significant developments today. This might indicate:\n"
            "- A quiet day in your tracked sources\n"
            "- The AI score threshold is too high\n"
            "- Your information sources need expansion\n\n"
            "Consider:\n"
            "1. Lowering the configured profile threshold\n"
            "2. Adding more diverse information sources\n"
            "3. Checking if the AI model is working correctly\n"
        ),
    },
    "zh": {
        "header": "Horizon 每日快遞",
        "source": "來源",
        "background": "背景",
        "discussion": "社區討論",
        "references": "參考連結",
        "tags": "標籤",
        "selected_items": "從 {total} 條內容中篩選出 {selected} 條重要資訊。",
        "overview_selected": "從 {total} 條內容中篩選出 {selected} 條重要資訊。",
        "overview_details": "下面會按內容逐條發送詳情，你可以只看感興趣的標題。",
        "item_position": "第 {index}/{total} 條",
        "published_at": "{dt.month}月{dt.day}日 {dt:%H:%M}",
        "collapsible_empty": "已分析 {total} 條內容，暫無達到重要性閾值的資訊。",
        "collapsible_details": "點擊下方新聞面板即可在飛書內展開閱讀全文。",
        "title_daily": "Horizon {date} 日報",
        "title_overview": "Horizon {date} 總覽",
        "title_collapsible": "Horizon {date} 摺疊日報",
        "wechat_budget_footer": "回覆任意訊息，以補充微信推送額度。",
        "wechat_test_message": "# Horizon 微信推送測試\n\n這是一條測試訊息。",
        "empty_analyzed": "已分析 {total} 條內容，但沒有達到重要性閾值的條目。",
        "empty_body": (
            "今日暫無重要動態，可能原因：\n"
            "- 今天關注的資訊來源較平靜\n"
            "- AI 評分門檻設定過高\n"
            "- 資訊來源種類有待擴充\n\n"
            "建議：\n"
            "1. 降低目前類別的篩選門檻\n"
            "2. 新增更多不同的資訊來源\n"
            "3. 檢查 AI 模型是否正常運作\n"
        ),
    },
    "ru": {
        "header": "Ежедневный дайджест Horizon",
        "source": "Источник",
        "background": "Контекст",
        "discussion": "Обсуждение",
        "references": "Ссылки",
        "tags": "Теги",
        "selected_items": "Отобрано {selected} из {total} материалов.",
        "overview_selected": "Отобрано {selected} из {total} материалов.",
        "overview_details": "Подробности будут отправлены отдельными сообщениями.",
        "item_position": "Материал {index}/{total}",
        "published_at": "{dt:%d.%m.%Y %H:%M}",
        "collapsible_empty": "Среди проанализированных материалов ({total}) ни один не достиг порога значимости.",
        "collapsible_details": "Разверните панели ниже, чтобы прочитать полный обзор в Feishu/Lark.",
        "title_daily": "Horizon {date}: ежедневный дайджест",
        "title_overview": "Horizon {date}: обзор",
        "title_collapsible": "Horizon {date}: дайджест с панелями",
        "wechat_budget_footer": "Ответьте боту любым сообщением, чтобы продлить лимит ответов WeChat.",
        "wechat_test_message": "# Тест WeChat Horizon\n\nЭто тестовое сообщение.",
        "empty_analyzed": "Среди проанализированных материалов ({total}) ни один не достиг порога значимости.",
        "empty_body": (
            "Сегодня нет важных новостей. Возможно, в источниках мало новых материалов "
            "или задан слишком высокий порог значимости.\n\n"
            "1. Снизьте порог значимости в настройках профиля.\n"
            "2. Добавьте другие источники.\n"
            "3. Проверьте, работает ли модель.\n"
        ),
    },
}


def get_labels(language: str) -> dict[str, str]:
    """Return UI labels for a language tag, falling back to English."""
    return LABELS.get(language.lower(), LABELS["en"])
