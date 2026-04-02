from __future__ import annotations

from pathlib import Path

from song_downloader.domain.models.subtitle_track import SubtitleTrack


class LrcWriter:
    def write(self, destination: Path, track: SubtitleTrack) -> Path:
        lines = [f"[{_fmt(cue.start_seconds)}]{cue.text}" for cue in track.cues if cue.text.strip()]
        destination.write_text("\n".join(lines), encoding="utf-8")
        return destination


def _fmt(seconds: float) -> str:
    minutes = int(seconds // 60)
    secs = seconds - (minutes * 60)
    return f"{minutes:02d}:{secs:05.2f}"
