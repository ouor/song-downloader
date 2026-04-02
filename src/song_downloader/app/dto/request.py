from __future__ import annotations

from pathlib import Path

from pydantic import BaseModel, model_validator


class DownloadRequest(BaseModel):
    playlist_url: str | None = None
    video_url: str | None = None
    extension: str = "mp3"
    language: str = "ko"
    dest_dir: Path

    @model_validator(mode="after")
    def validate_source(self) -> "DownloadRequest":
        if bool(self.playlist_url) == bool(self.video_url):
            raise ValueError("Exactly one of playlist_url or video_url must be set.")
        return self
