from __future__ import annotations

import locale

DEFAULT_OUTPUT_TEMPLATE_EXTENSION = "mp3"

LANGUAGE_NAME_MAP = {
    "english": "en",
    "japanese": "ja",
    "korean": "ko",
}


def get_default_language() -> str:
    candidates = [
        locale.getlocale()[0],
        _safe_getdefaultlocale(),
    ]
    for candidate in candidates:
        normalized = _normalize_locale_language(candidate)
        if normalized:
            return normalized
    return "en"


def _safe_getdefaultlocale() -> str | None:
    getter = getattr(locale, "getdefaultlocale", None)
    if getter is None:
        return None
    result = getter()
    if not result:
        return None
    return result[0]


def _normalize_locale_language(value: str | None) -> str | None:
    if not value:
        return None
    token = value.split(".")[0].split("_")[0].split("-")[0].strip().lower()
    if not token:
        return None
    if len(token) in {2, 3} and token.isascii():
        return token
    return LANGUAGE_NAME_MAP.get(token)
