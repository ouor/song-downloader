from __future__ import annotations

import json
from pathlib import Path

import yt_dlp

from song_downloader.app.dto.request import DownloadRequest
from song_downloader.app.dto.result import DownloadResult, DownloadedItem
from song_downloader.domain.models.video_info import VideoInfo
from song_downloader.infra.ffmpeg.cover_art import prepare_thumbnail_for_embedding
from song_downloader.infra.filesystem.paths import (
    build_raw_output_dir,
    ensure_directory,
    move_to_directory,
)
from song_downloader.infra.lyrics.subtitle_normalizer import parse_vtt_file
from song_downloader.infra.youtube.ytdlp_options import build_download_options, build_info_options
from song_downloader.infra.youtube.ytdlp_progress_hook import build_progress_hook


class YtDlpClient:
    def __init__(self, settings, presenter) -> None:
        self.settings = settings
        self.presenter = presenter

    def download_video(self, request: DownloadRequest) -> DownloadResult:
        ensure_directory(request.dest_dir)
        ensure_directory(build_raw_output_dir(request.dest_dir))
        info = self._extract_info(request.video_url, request)
        self._write_info_json(info, request.dest_dir)
        artifacts = self._download(request.video_url, request)
        item = self._build_item(info, artifacts, request.video_url, request.language)
        return DownloadResult(success=item.success, items=[item])

    def download_playlist(self, request: DownloadRequest) -> DownloadResult:
        ensure_directory(request.dest_dir)
        ensure_directory(build_raw_output_dir(request.dest_dir))
        info = self._extract_info(request.playlist_url, request)
        self._write_info_json(info, request.dest_dir)
        artifacts = self._download(request.playlist_url, request)
        entries = info.get("entries") or []
        items = [
            self._build_item(
                entry,
                artifacts,
                entry.get("webpage_url") or request.playlist_url,
                request.language,
            )
            for entry in entries
        ]
        if not items:
            items = [self._build_item(info, artifacts, request.playlist_url, request.language)]
        return DownloadResult(success=all(item.success for item in items), items=items)

    def _extract_info(self, url: str, request: DownloadRequest) -> dict:
        opts = build_info_options(request)
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return ydl.sanitize_info(info)

    def _download(self, url: str, request: DownloadRequest) -> dict[str, list[Path]]:
        raw_dir = build_raw_output_dir(request.dest_dir)
        before = {path.resolve() for path in raw_dir.glob("*")}
        opts = build_download_options(request, build_progress_hook(self.presenter))
        with yt_dlp.YoutubeDL(opts) as ydl:
            ydl.download([url])
        after = [path.resolve() for path in raw_dir.glob("*") if path.resolve() not in before]
        return {
            "audio": sorted(path for path in after if path.suffix.casefold() == f".{request.extension}".casefold()),
            "subtitles": sorted(path for path in after if path.suffix.casefold() == ".vtt"),
            "thumbnails": sorted(
                path
                for path in after
                if path.suffix.casefold() in {".jpg", ".jpeg", ".png", ".webp"}
            ),
        }

    def _build_item(
        self,
        info: dict,
        artifacts: dict[str, list[Path]],
        source_url: str,
        language: str,
    ) -> DownloadedItem:
        video = VideoInfo(
            source_url=source_url,
            video_id=info.get("id"),
            title=info.get("title"),
            uploader=info.get("uploader") or info.get("channel"),
            thumbnail_url=info.get("thumbnail"),
            webpage_url=info.get("webpage_url"),
        )
        output_path = self._match_downloaded_file(video, artifacts["audio"])
        if output_path is not None:
            output_path = move_to_directory(output_path, output_path.parent.parent)
        subtitle_path = self._match_companion_file(video, artifacts["subtitles"])
        thumbnail_path = prepare_thumbnail_for_embedding(
            self._match_companion_file(video, artifacts["thumbnails"])
        )
        subtitle_track = parse_vtt_file(subtitle_path, language) if subtitle_path else None
        return DownloadedItem(
            source_url=source_url,
            output_path=output_path,
            subtitle_path=subtitle_path,
            thumbnail_path=thumbnail_path,
            title=video.title,
            artist=video.uploader,
            subtitle_track=subtitle_track,
            success=output_path is not None,
            message=None if output_path else "Downloaded file could not be matched.",
        )

    def _write_info_json(self, info: dict, dest_dir: Path) -> None:
        raw_dir = build_raw_output_dir(dest_dir)
        info_id = info.get("id") or "unknown"
        info_path = raw_dir / f"{info_id}.info.json"
        info_path.write_text(
            json.dumps(info, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def _match_downloaded_file(self, video: VideoInfo, downloaded_files: list[Path]) -> Path | None:
        if not downloaded_files:
            return None
        if video.video_id:
            for path in downloaded_files:
                if path.stem == video.video_id:
                    return path
        if video.title:
            normalized_title = video.title.casefold()
            for path in downloaded_files:
                if normalized_title in path.stem.casefold():
                    return path
        return downloaded_files[-1]

    def _match_companion_file(self, video: VideoInfo, candidates: list[Path]) -> Path | None:
        if not candidates:
            return None
        if video.video_id:
            for path in candidates:
                if path.stem == video.video_id or path.stem.startswith(f"{video.video_id}."):
                    return path
        if video.title:
            normalized_title = video.title.casefold()
            for path in candidates:
                if normalized_title in path.stem.casefold():
                    return path
        return candidates[-1]
