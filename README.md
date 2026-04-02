# song-downloader

YouTube music downloader CLI built on top of `yt_dlp.YoutubeDL`.

This project downloads audio from a YouTube video or playlist, converts it to `mp3`, `m4a`, or `ogg`, embeds common metadata, and keeps raw download artifacts in a separate `_raw` directory.

## Features

- Uses `yt-dlp` through Python `import`, not subprocess CLI wrapping
- Downloads from a single YouTube video or a playlist
- Converts audio to `mp3`, `m4a`, or `ogg`
- Uses the YouTube video ID as the final filename
- Embeds title, artist, cover art, lyrics, and source URL into audio metadata
- Writes `LRC` and `SRT` sidecar files for `m4a` and `ogg`
- Stores raw source artifacts such as subtitles, thumbnails, and metadata JSON in `_raw`

## Requirements

- Python `3.12+`
- `uv`
- `ffmpeg`

`ffmpeg` must be available on `PATH`.

## Installation

```bash
uv sync
```

## Usage

```bash
uv run download [-p PLAYLIST_URL] [-v VIDEO_URL] [-e {ogg|m4a|mp3}] [-l LANGUAGE] [-d DEST_DIR]
```

Examples:

```bash
uv run download -v "https://www.youtube.com/watch?v=pIuQ_us5W4Y"
uv run download -v "https://www.youtube.com/watch?v=pIuQ_us5W4Y" -e m4a
uv run download -p "https://www.youtube.com/playlist?list=..."
uv run download -v "https://www.youtube.com/watch?v=pIuQ_us5W4Y" -l ja -d "./downloads/custom"
```

## CLI Options

- `-v`, `--video-url`: YouTube video URL
- `-p`, `--playlist-url`: YouTube playlist URL
- `-e`, `--extension`: Output audio format. One of `mp3`, `m4a`, `ogg`. Default: `mp3`
- `-l`, `--language`: Preferred subtitle language. Default: current system locale language
- `-d`, `--dest-dir`: Output directory. Default: `./downloads/{current_date}`

## Output Layout

Example:

```text
downloads/2026-04-02/example/
├─ pIuQ_us5W4Y.mp3
└─ _raw/
   ├─ pIuQ_us5W4Y.info.json
   ├─ pIuQ_us5W4Y.ko.vtt
   ├─ pIuQ_us5W4Y.webp
   └─ pIuQ_us5W4Y.jpg
```

For `m4a` and `ogg`, sidecar lyrics files are also written next to the audio file:

```text
downloads/2026-04-02/example/
├─ pIuQ_us5W4Y.m4a
├─ pIuQ_us5W4Y.lrc
├─ pIuQ_us5W4Y.srt
└─ _raw/
   └─ ...
```

Rules:

- Final audio filename is always `{video_id}.{ext}`
- Raw source artifacts are stored under `{dest_dir}/_raw`
- `mp3` does not produce `LRC` or `SRT`
- `m4a` and `ogg` do produce `LRC` and `SRT`

## Metadata Mapping

Common mapping:

- title: YouTube video title
- artist: YouTube uploader or channel
- cover art: YouTube thumbnail
- source URL: original YouTube video URL

Lyrics mapping:

- `mp3`
  - unsynced lyrics: `USLT`
  - synced lyrics: `SYLT`
  - source URL: `WOAS` and `WXXX:SOURCE_URL`
- `m4a`
  - lyrics: `©lyr`
  - source URL: `----:com.apple.iTunes:SOURCE_URL`
- `ogg`
  - lyrics: `LYRICS`
  - source URL: `SOURCE_URL`

## Raw Metadata JSON

`_raw/{video_id}.info.json` stores the sanitized `yt-dlp` extraction result.

This is useful for:

- debugging metadata issues
- checking available subtitles
- inspecting thumbnails and format information
- keeping a reproducible snapshot of source metadata

## Notes About Language

- The default subtitle language comes from the current system locale
- The subtitle language is a preference, not a guarantee
- YouTube metadata may contain subtitle language information, but it does not always contain a reliable “song language” field
- Automatic captions can help infer language, but should be treated as a heuristic

## Current Limitations

- Playlist handling exists, but per-item matching and metadata behavior may still need more hardening
- Some YouTube requests may hit rate limits such as HTTP `429`
- Thumbnail processing may produce both original and converted image files in `_raw`
- Language detection for the song itself is not finalized yet

## Development

Run tests:

```bash
uv run pytest
```

Show CLI help:

```bash
uv run download --help
```
