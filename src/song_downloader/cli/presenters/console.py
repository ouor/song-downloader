from __future__ import annotations

from song_downloader.app.dto.result import DownloadResult


class ConsolePresenter:
    def info(self, message: str) -> None:
        print(message)

    def warn(self, message: str) -> None:
        print(f"[warn] {message}")

    def error(self, message: str) -> None:
        print(f"[error] {message}")

    def progress(self, message: str) -> None:
        print(message)

    def render_summary(self, result: DownloadResult) -> None:
        status = "completed" if result.success else "failed"
        print(f"{status}: {len(result.items)} item(s)")
