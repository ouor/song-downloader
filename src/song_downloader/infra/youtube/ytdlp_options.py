from __future__ import annotations

from pathlib import Path

from song_downloader.app.dto.request import DownloadRequest
from song_downloader.infra.filesystem.paths import build_raw_output_dir

PREFERRED_CODEC_BY_EXTENSION = {
    "mp3": "mp3",
    "m4a": "m4a",
    "ogg": "vorbis",
}


def build_output_template(dest_dir: Path) -> str:
    return str(dest_dir / "%(id)s.%(ext)s")


def build_info_options(request: DownloadRequest) -> dict:
    return {
        "quiet": True,
        "no_warnings": True,
        "skip_download": True,
        "extract_flat": False,
        "playlistend": None,
    }


def build_download_options(request: DownloadRequest, progress_hook) -> dict:
    raw_dir = build_raw_output_dir(request.dest_dir)
    return {
        "quiet": True,
        "no_warnings": True,
        "ignoreerrors": "only_download",
        "format": "bestaudio/best",
        "paths": {"home": str(raw_dir)},
        "outtmpl": {"default": build_output_template(raw_dir)},
        "writethumbnail": True,
        "writesubtitles": True,
        "writeautomaticsub": True,
        "subtitleslangs": [request.language],
        "subtitlesformat": "vtt",
        "progress_hooks": [progress_hook],
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": PREFERRED_CODEC_BY_EXTENSION[request.extension],
                "preferredquality": "0",
            },
        ],
    }
