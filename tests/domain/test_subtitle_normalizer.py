from pathlib import Path

from song_downloader.infra.lyrics.subtitle_normalizer import parse_vtt_file


def test_parse_vtt_file_reads_cues(tmp_path: Path) -> None:
    subtitle = tmp_path / "sample.vtt"
    subtitle.write_text(
        "WEBVTT\n\n00:00:01.000 --> 00:00:03.000\nhello world\n\n00:00:03.500 --> 00:00:05.000\nnext line\n",
        encoding="utf-8",
    )

    track = parse_vtt_file(subtitle, "en")

    assert len(track.cues) == 2
    assert track.cues[0].text == "hello world"
