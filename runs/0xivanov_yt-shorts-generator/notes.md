# Run notes: 0xivanov/yt-shorts-generator (2026-12-17)

Tool: yt-shorts-generator, commit f232b95 (last push July 2024). Machine: Mac M1 Pro, macOS 14.6, no paid calls. Driven by Claude Code.

Result: **Does another task**.

## What the tool does

A Go server (`:8080`) with two endpoints, `/addChannel?username=` and `/removeChannel`. Per its README it watches a YouTube channel: every minute it asks the YouTube Data API for the latest video, downloads it with `yt-dlp`, transcribes it with `scripts/transcript.py` (faster-whisper), asks OpenAI (`gpt-3.5-turbo`, in `upload_listener.go`) for a segment of about 30 s and calls `scripts/editor.py` to cut, subtitle and add music. There is no documented way to give it a local video.

## Security review (before installing)

- All code read: `main.go`, `upload_listener.go`, `scripts/transcript.py` and `scripts/editor.py` (855 lines). No obfuscation, no base64, no reads of `~/.ssh` or the Keychain, no traffic outside the task (only OpenAI and YouTube through their SDKs).
- **Finding:** the repo commits `ffmpeg` and `ffprobe` as x86_64 Mach-O binaries, and `transcript.py` sets `IMAGEIO_FFMPEG_EXE="./ffmpeg"`. Under the test rules (no bundled binaries from repos with fewer than 100 stars) **they were not run**, so `transcript.py` was not run on the local video either.
- Nothing risky was executed; the code itself is clean.

## Steps

1. Clone (no hooks). 20:40:19.
2. `osh scan .`: OpenAI (covered, default) and YouTube (free API, own account, not covered by OSH).
3. Install: `uv pip install -r requirements.txt` (moviepy, faster-whisper) in a `.venv` with Python 3.11 and `go build` of the server. No errors. Done at 20:41:01, about 1 min. Dependencies are not pinned.
4. `.env` with empty `OPENAI_API_KEY=` and `YOUTUBE_API_KEY=` (no real key) and `osh run -- ./ytserver`. The server starts (`Starting server at port 8080`).
5. `curl /addChannel?username=test` returns HTTP 500: `Error creating YouTube service: credentials: could not find default credentials`. Without `YOUTUBE_API_KEY` you cannot even register a channel.

## Why the task was not done

- The only input is a **YouTube channel** (Data API v3 with your own key, which OSH does not cover) and the download from YouTube with `yt-dlp`. It does not take a local video file. The OpenAI selection lives inside the server loop (`processTranscripts`), with no separate CLI.
- Doing the task with the given video would mean changing the Go code or doing the selection and edit by hand, which the test rules forbid.
- Failure cause recorded: provider not covered (YouTube Data API, which also needs your own account), with the caveat that even with a key the input does not fit.
- Cost: $0. OpenAI was never called.

## Agent usability: "Needs help"

No GUI: it is a server with an HTTP API, so an agent can drive it. But it does not take the requested input and needs a YouTube key that an agent cannot get alone.

## License

No LICENSE file; GitHub reports no license. Without a license, the code is not open source in the legal sense.

## Files

- [log.txt](log.txt): trimmed install and startup log.
