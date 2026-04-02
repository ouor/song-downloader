from __future__ import annotations

import base64
from pathlib import Path

from mutagen.flac import Picture
from mutagen.oggvorbis import OggVorbis


class OggWriter:
    def write(self, audio_path: Path, metadata: dict) -> None:
        tags = OggVorbis(audio_path)
        if metadata.get("title"):
            tags["TITLE"] = [metadata["title"]]
        if metadata.get("artist"):
            tags["ARTIST"] = [metadata["artist"]]
        if metadata.get("source_url"):
            tags["SOURCE_URL"] = [metadata["source_url"]]
        track = metadata.get("subtitle_track")
        if track and track.cues:
            tags["LYRICS"] = ["\n".join(cue.text for cue in track.cues)]
        thumbnail_path = metadata.get("thumbnail_path")
        if thumbnail_path and thumbnail_path.exists():
            picture = Picture()
            picture.data = thumbnail_path.read_bytes()
            picture.type = 3
            picture.mime = _guess_mime(thumbnail_path)
            tags["metadata_block_picture"] = [base64.b64encode(picture.write()).decode("ascii")]
        tags.save()


def _guess_mime(path: Path) -> str:
    return {
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".png": "image/png",
        ".webp": "image/webp",
    }.get(path.suffix.casefold(), "image/jpeg")
