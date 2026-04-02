from pathlib import Path

from song_downloader.app.dto.request import DownloadRequest
from song_downloader.infra.youtube.ytdlp_options import build_download_options


def test_build_download_options_uses_requested_language_and_extension() -> None:
    request = DownloadRequest(
        video_url="https://youtu.be/example",
        extension="m4a",
        language="ja",
        dest_dir=Path("downloads"),
    )

    options = build_download_options(request, lambda _: None)

    assert options["subtitleslangs"][0] == "ja"
    assert options["postprocessors"][0]["preferredcodec"] == "m4a"
