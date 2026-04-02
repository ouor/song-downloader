from __future__ import annotations

from datetime import datetime
from pathlib import Path
import shutil


def build_default_output_dir(dest_dir: str | None) -> Path:
    if dest_dir:
        return Path(dest_dir).resolve()
    today = datetime.now().strftime("%Y-%m-%d")
    return Path("downloads").joinpath(today).resolve()


def ensure_directory(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    return path


def build_raw_output_dir(dest_dir: Path) -> Path:
    return dest_dir / "_raw"


def move_to_directory(source: Path, destination_dir: Path) -> Path:
    ensure_directory(destination_dir)
    destination = destination_dir / source.name
    if source.resolve() == destination.resolve():
        return destination
    shutil.move(str(source), str(destination))
    return destination
