from __future__ import annotations


def text_for_unsynced_lyrics(lines: list[str]) -> str:
    return "\n".join(line.strip() for line in lines if line.strip())
