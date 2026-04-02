from __future__ import annotations

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="download",
        description="Download audio from YouTube videos or playlists.",
    )
    source_group = parser.add_mutually_exclusive_group(required=True)
    source_group.add_argument("-p", "--playlist-url", help="YouTube playlist URL.")
    source_group.add_argument("-v", "--video-url", help="YouTube video URL.")
    parser.add_argument(
        "-e",
        "--extension",
        choices=("ogg", "m4a", "mp3"),
        default="mp3",
        help="Target audio extension.",
    )
    parser.add_argument(
        "-l",
        "--language",
        default=None,
        help="Preferred subtitle language. Defaults to the current system locale language.",
    )
    parser.add_argument(
        "-d",
        "--dest-dir",
        help="Destination directory. Defaults to ./downloads/{current_date}.",
    )
    return parser
