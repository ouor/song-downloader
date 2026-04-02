from __future__ import annotations

from pathlib import Path


def build_sidecar_paths(audio_path: Path) -> tuple[Path, Path]:
    return audio_path.with_suffix(".lrc"), audio_path.with_suffix(".srt")
