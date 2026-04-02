from __future__ import annotations

from pathlib import Path

from pydantic import BaseModel


class AppSettings(BaseModel):
    default_extension: str
    default_language: str
    default_output_dir: Path
