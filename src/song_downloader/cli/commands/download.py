from __future__ import annotations

import argparse

from song_downloader.app.dto.request import DownloadRequest
from song_downloader.app.usecases.download_playlist import DownloadPlaylistUseCase
from song_downloader.app.usecases.download_video import DownloadVideoUseCase
from song_downloader.cli.presenters.console import ConsolePresenter
from song_downloader.config.defaults import DEFAULT_OUTPUT_TEMPLATE_EXTENSION, get_default_language
from song_downloader.config.settings import AppSettings
from song_downloader.infra.filesystem.paths import build_default_output_dir
from song_downloader.infra.youtube.ytdlp_client import YtDlpClient


def run_download_command(args: argparse.Namespace) -> int:
    presenter = ConsolePresenter()
    language = args.language or get_default_language()
    settings = AppSettings(
        default_extension=args.extension or DEFAULT_OUTPUT_TEMPLATE_EXTENSION,
        default_language=language,
        default_output_dir=build_default_output_dir(args.dest_dir),
    )
    request = DownloadRequest(
        playlist_url=args.playlist_url,
        video_url=args.video_url,
        extension=args.extension,
        language=language,
        dest_dir=build_default_output_dir(args.dest_dir),
    )
    downloader = YtDlpClient(settings=settings, presenter=presenter)
    if request.playlist_url:
        result = DownloadPlaylistUseCase(downloader, presenter).run(request)
    else:
        result = DownloadVideoUseCase(downloader, presenter).run(request)
    presenter.render_summary(result)
    return 0 if result.success else 1
