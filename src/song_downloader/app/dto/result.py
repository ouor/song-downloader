from __future__ import annotations

from pathlib import Path

from pydantic import BaseModel, Field

from song_downloader.domain.models.subtitle_track import SubtitleTrack


class DownloadedItem(BaseModel):
    source_url: str
    output_path: Path | None = None
    lyrics_path: Path | None = None
    subtitle_path: Path | None = None
    thumbnail_path: Path | None = None
    title: str | None = None
    artist: str | None = None
    subtitle_track: SubtitleTrack | None = None
    success: bool = True
    message: str | None = None


class DownloadResult(BaseModel):
    success: bool = True
    items: list[DownloadedItem] = Field(default_factory=list)
