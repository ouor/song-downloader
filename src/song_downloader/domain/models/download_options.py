from __future__ import annotations

from pathlib import Path

from pydantic import BaseModel


class DownloadOptions(BaseModel):
    source_url: str
    extension: str
    language: str
    dest_dir: Path
    is_playlist: bool = False
