from __future__ import annotations

LANGUAGE_TO_ID3 = {
    "ko": "kor",
    "ja": "jpn",
    "en": "eng",
}


def to_id3_language(language: str) -> str:
    normalized = (language or "eng").strip().lower()
    if len(normalized) == 3 and normalized.isascii():
        return normalized
    return LANGUAGE_TO_ID3.get(normalized, "eng")
