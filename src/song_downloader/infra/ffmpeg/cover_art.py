from __future__ import annotations

import subprocess
from pathlib import Path


EMBEDDABLE_SUFFIXES = {".jpg", ".jpeg", ".png"}


def prepare_thumbnail_for_embedding(thumbnail_path: Path | None) -> Path | None:
    if thumbnail_path is None or not thumbnail_path.exists():
        return None
    if thumbnail_path.suffix.casefold() in EMBEDDABLE_SUFFIXES:
        return thumbnail_path
    converted_path = thumbnail_path.with_suffix(".jpg")
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(thumbnail_path),
            str(converted_path),
        ],
        check=True,
        capture_output=True,
    )
    return converted_path if converted_path.exists() else None
