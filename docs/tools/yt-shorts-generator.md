# Can yt-shorts-generator make a YouTube Short from a local video? Test results (2026-12-17)

**No: it clips the latest upload of a YouTube channel and cannot take a local file.** It is a Go server that polls a channel, downloads the newest video, asks OpenAI for a segment of about 30 seconds and cuts it with subtitles and music. Without your own YouTube Data API key it answers HTTP 500, so OpenAI was never called. Result: **Does another task**, $0, 1 minute to install. It has no license file.

| | |
|---|---|
| Repo | [0xivanov/yt-shorts-generator](https://github.com/0xivanov/yt-shorts-generator) (1 star on 2026-12-17; last push July 2024) |
| Version tested | commit f232b95 |
| License | **No license** (no LICENSE file; GitHub reports none) |
| Agent interface | HTTP API: `/addChannel?username=` and `/removeChannel` |
| Accounts | YouTube Data API v3 key (yours, free); OpenAI (`gpt-3.5-turbo`) for segment picking |
| Paid APIs | OpenAI, never reached |

## What happened in the test?

- Code read in full (855 lines of Go and Python): clean. It commits x86_64 `ffmpeg` and `ffprobe` binaries, which were not run.
- `uv pip install -r requirements.txt` and `go build`: about 1 minute, no errors.
- `./ytserver` starts; `curl /addChannel?username=test` returns `HTTP 500: Error creating YouTube service: credentials: could not find default credentials`. See [log.txt](../../runs/0xivanov_yt-shorts-generator/log.txt).
- Even with a key, the input is a channel, not a file: doing the task would need code changes.

## Files

- [Run notes](../../runs/0xivanov_yt-shorts-generator/notes.md) · [result.json](../../runs/0xivanov_yt-shorts-generator/result.json) · [log.txt](../../runs/0xivanov_yt-shorts-generator/log.txt)

[Back to the benchmark](../../README.md)
