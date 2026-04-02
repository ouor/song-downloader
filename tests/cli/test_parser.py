from song_downloader.cli.parser import build_parser


def test_parser_accepts_video_url() -> None:
    parser = build_parser()
    args = parser.parse_args(["-v", "https://youtu.be/example"])
    assert args.video_url == "https://youtu.be/example"
    assert args.extension == "mp3"
    assert args.language is None
