from __future__ import annotations

from pathlib import Path

from mutagen.mp4 import MP4, MP4Cover


class M4aWriter:
    def write(self, audio_path: Path, metadata: dict) -> None:
        tags = MP4(audio_path)
        if metadata.get("title"):
            tags["\xa9nam"] = [metadata["title"]]
        if metadata.get("artist"):
            tags["\xa9ART"] = [metadata["artist"]]
        if metadata.get("source_url"):
            tags["----:com.apple.iTunes:SOURCE_URL"] = [metadata["source_url"].encode("utf-8")]
        track = metadata.get("subtitle_track")
        if track and track.cues:
            tags["\xa9lyr"] = ["\n".join(cue.text for cue in track.cues)]
        thumbnail_path = metadata.get("thumbnail_path")
        if thumbnail_path and thumbnail_path.exists():
            cover = _build_cover(thumbnail_path)
            if cover is not None:
                tags["covr"] = [cover]
        tags.save()


def _build_cover(path: Path) -> MP4Cover | None:
    suffix = path.suffix.casefold()
    if suffix in {".jpg", ".jpeg"}:
        return MP4Cover(path.read_bytes(), imageformat=MP4Cover.FORMAT_JPEG)
    if suffix == ".png":
        return MP4Cover(path.read_bytes(), imageformat=MP4Cover.FORMAT_PNG)
    return None
