from __future__ import annotations

from pathlib import Path

from mutagen.id3 import APIC, ID3, ID3NoHeaderError, SYLT, TIT2, TPE1, USLT, WOAS, WXXX, Encoding
from song_downloader.utils.langcodes import to_id3_language

class Mp3Writer:
    def write(self, audio_path: Path, metadata: dict) -> None:
        try:
            tags = ID3(audio_path)
        except ID3NoHeaderError:
            tags = ID3()
        tags.delall("TIT2")
        tags.delall("TPE1")
        tags.delall("USLT")
        tags.delall("SYLT")
        tags.delall("APIC")
        tags.delall("WOAS")
        tags.delall("WXXX")
        if metadata.get("title"):
            tags.add(TIT2(encoding=Encoding.UTF8, text=metadata["title"]))
        if metadata.get("artist"):
            tags.add(TPE1(encoding=Encoding.UTF8, text=metadata["artist"]))
        if metadata.get("source_url"):
            tags.add(WOAS(url=metadata["source_url"]))
            tags.add(WXXX(encoding=Encoding.UTF8, desc="SOURCE_URL", url=metadata["source_url"]))
        track = metadata.get("subtitle_track")
        if track and track.cues:
            text = "\n".join(cue.text for cue in track.cues)
            language = to_id3_language(track.language)
            tags.add(USLT(encoding=Encoding.UTF8, lang=language, text=text))
            tags.add(
                SYLT(
                    encoding=Encoding.UTF8,
                    lang=language,
                    format=2,
                    type=1,
                    text=[(cue.text, int(cue.start_seconds * 1000)) for cue in track.cues],
                )
            )
        thumbnail_path = metadata.get("thumbnail_path")
        if thumbnail_path and thumbnail_path.exists():
            tags.add(
                APIC(
                    encoding=Encoding.UTF8,
                    mime=_guess_mime(thumbnail_path),
                    type=3,
                    desc="Cover",
                    data=thumbnail_path.read_bytes(),
                )
            )
        tags.save(audio_path)


def _guess_mime(path: Path) -> str:
    return {
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".png": "image/png",
        ".webp": "image/webp",
    }.get(path.suffix.casefold(), "image/jpeg")
