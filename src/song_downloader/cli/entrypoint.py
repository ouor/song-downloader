from __future__ import annotations

from song_downloader.cli.commands.download import run_download_command
from song_downloader.cli.parser import build_parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return run_download_command(args)
