from __future__ import annotations

from pathlib import Path

from pydantic import BaseModel


class VideoInfo(BaseModel):
    source_url: str
    video_id: str | None = None
    title: str | None = None
    uploader: str | None = None
    thumbnail_url: str | None = None
    webpage_url: str | None = None
    audio_path: Path | None = None
    thumbnail_path: Path | None = None
