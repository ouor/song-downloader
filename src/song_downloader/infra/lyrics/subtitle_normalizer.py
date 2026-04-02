from __future__ import annotations

import re
from pathlib import Path

from song_downloader.domain.models.subtitle_track import SubtitleCue, SubtitleTrack

TIMECODE_RE = re.compile(
    r"(?P<start>\d{2}:\d{2}:\d{2}\.\d{3})\s+-->\s+(?P<end>\d{2}:\d{2}:\d{2}\.\d{3})"
)
TAG_RE = re.compile(r"<[^>]+>")


def parse_vtt_file(path: Path, language: str) -> SubtitleTrack:
    cues: list[SubtitleCue] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    index = 0
    while index < len(lines):
        line = lines[index].strip()
        match = TIMECODE_RE.match(line)
        if not match:
            index += 1
            continue
        start_seconds = _parse_timecode(match.group("start"))
        end_seconds = _parse_timecode(match.group("end"))
        index += 1
        text_lines: list[str] = []
        while index < len(lines) and lines[index].strip():
            stripped = TAG_RE.sub("", lines[index]).strip()
            if stripped and not stripped.startswith("NOTE"):
                text_lines.append(stripped)
            index += 1
        text = " ".join(dict.fromkeys(text_lines))
        if text:
            cues.append(SubtitleCue(start_seconds=start_seconds, end_seconds=end_seconds, text=text))
        index += 1
    return SubtitleTrack(language=language, cues=cues)


def _parse_timecode(value: str) -> float:
    hours, minutes, seconds = value.split(":")
    return (int(hours) * 3600) + (int(minutes) * 60) + float(seconds)
