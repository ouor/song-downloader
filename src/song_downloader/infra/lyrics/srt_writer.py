from __future__ import annotations

from pathlib import Path

from song_downloader.domain.models.subtitle_track import SubtitleTrack


class SrtWriter:
    def write(self, destination: Path, track: SubtitleTrack) -> Path:
        blocks: list[str] = []
        for index, cue in enumerate(track.cues, start=1):
            blocks.append(
                f"{index}\n{_fmt(cue.start_seconds)} --> {_fmt(cue.end_seconds)}\n{cue.text}\n"
            )
        destination.write_text("\n".join(blocks), encoding="utf-8")
        return destination


def _fmt(seconds: float) -> str:
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int(round((seconds - int(seconds)) * 1000))
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"
