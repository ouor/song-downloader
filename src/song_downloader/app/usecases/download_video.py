from __future__ import annotations

from song_downloader.app.dto.request import DownloadRequest
from song_downloader.app.dto.result import DownloadResult
from song_downloader.app.usecases.write_audio_tags import WriteAudioTagsUseCase
from song_downloader.app.usecases.write_lyrics_files import WriteLyricsFilesUseCase


class DownloadVideoUseCase:
    def __init__(self, downloader, presenter) -> None:
        self.downloader = downloader
        self.presenter = presenter
        self.write_lyrics = WriteLyricsFilesUseCase(presenter)
        self.write_tags = WriteAudioTagsUseCase(presenter)

    def run(self, request: DownloadRequest) -> DownloadResult:
        self.presenter.info("Downloading single video...")
        result = self.downloader.download_video(request)
        self.write_lyrics.run(result, request.extension)
        self.write_tags.run(result, request.extension)
        return result
