from __future__ import annotations

from song_downloader.app.dto.result import DownloadResult
from song_downloader.domain.services.metadata_mapping import build_sidecar_paths
from song_downloader.infra.lyrics.lrc_writer import LrcWriter
from song_downloader.infra.lyrics.srt_writer import SrtWriter


class WriteLyricsFilesUseCase:
    def __init__(self, presenter) -> None:
        self.presenter = presenter
        self.lrc_writer = LrcWriter()
        self.srt_writer = SrtWriter()

    def run(self, result: DownloadResult, extension: str) -> None:
        if extension == "mp3":
            return
        for item in result.items:
            if not item.output_path or not item.subtitle_track:
                continue
            lrc_path, srt_path = build_sidecar_paths(item.output_path)
            item.lyrics_path = self.lrc_writer.write(lrc_path, item.subtitle_track)
            item.subtitle_path = self.srt_writer.write(srt_path, item.subtitle_track)
            self.presenter.info(f"wrote lyrics sidecars for {item.output_path.name}")
