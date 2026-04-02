from __future__ import annotations

from typing import Protocol

from song_downloader.app.dto.request import DownloadRequest
from song_downloader.app.dto.result import DownloadResult


class DownloaderPort(Protocol):
    def download_video(self, request: DownloadRequest) -> DownloadResult: ...

    def download_playlist(self, request: DownloadRequest) -> DownloadResult: ...
