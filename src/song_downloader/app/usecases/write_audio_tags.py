from __future__ import annotations

from song_downloader.app.dto.result import DownloadResult
from song_downloader.infra.tags.m4a_writer import M4aWriter
from song_downloader.infra.tags.mp3_writer import Mp3Writer
from song_downloader.infra.tags.ogg_writer import OggWriter


class WriteAudioTagsUseCase:
    def __init__(self, presenter) -> None:
        self.presenter = presenter
        self.writers = {
            "mp3": Mp3Writer(),
            "m4a": M4aWriter(),
            "ogg": OggWriter(),
        }

    def run(self, result: DownloadResult, extension: str) -> None:
        writer = self.writers.get(extension)
        if writer is None:
            self.presenter.warn(f"unsupported tag writer for extension: {extension}")
            return
        for item in result.items:
            if not item.output_path:
                continue
            writer.write(
                item.output_path,
                {
                    "title": item.title,
                    "artist": item.artist,
                    "source_url": item.source_url,
                    "thumbnail_path": item.thumbnail_path,
                    "subtitle_track": item.subtitle_track,
                },
            )
            self.presenter.info(f"updated tags for {item.output_path.name}")
