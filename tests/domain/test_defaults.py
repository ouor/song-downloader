from song_downloader.config import defaults


def test_normalize_locale_language_handles_bcp47() -> None:
    assert defaults._normalize_locale_language("ko-KR") == "ko"


def test_normalize_locale_language_handles_windows_names() -> None:
    assert defaults._normalize_locale_language("Korean_Korea") == "ko"
