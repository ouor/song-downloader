from __future__ import annotations

from song_downloader.app.dto.request import DownloadRequest
from song_downloader.app.dto.result import DownloadResult
from song_downloader.app.usecases.write_audio_tags import WriteAudioTagsUseCase
from song_downloader.app.usecases.write_lyrics_files import WriteLyricsFilesUseCase


class DownloadPlaylistUseCase:
    def __init__(self, downloader, presenter) -> None:
        self.downloader = downloader
        self.presenter = presenter
        self.write_lyrics = WriteLyricsFilesUseCase(presenter)
        self.write_tags = WriteAudioTagsUseCase(presenter)

    def run(self, request: DownloadRequest) -> DownloadResult:
        self.presenter.info("Downloading playlist...")
        result = self.downloader.download_playlist(request)
        self.write_lyrics.run(result, request.extension)
        self.write_tags.run(result, request.extension)
        return result
