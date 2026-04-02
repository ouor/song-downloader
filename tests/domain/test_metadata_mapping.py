from pathlib import Path

from song_downloader.domain.services.metadata_mapping import build_sidecar_paths
from song_downloader.infra.filesystem.paths import build_raw_output_dir


def test_build_sidecar_paths() -> None:
    lrc_path, srt_path = build_sidecar_paths(Path("track.mp3"))
    assert lrc_path == Path("track.lrc")
    assert srt_path == Path("track.srt")


def test_build_raw_output_dir() -> None:
    assert build_raw_output_dir(Path("downloads/2026-04-02")) == Path("downloads/2026-04-02/_raw")
