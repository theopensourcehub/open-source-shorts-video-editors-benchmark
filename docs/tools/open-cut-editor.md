# Can open-cut-editor make a YouTube Short with an AI agent? Test results (2026-12-17)

**No: it is a desktop editor with no CLI or API, so an agent cannot drive it.** open-cut-editor ("Open Cut") is a Tauri app (React, Rust, FFmpeg) with silence removal, SRT subtitles and 9:16 export, all through its interface. Result: **GUI only**, $0. The edit was not attempted by other means, and the app could not be built on the test machine because Rust was not installed.

| | |
|---|---|
| Repo | [Dogiakno/open-cut-editor](https://github.com/Dogiakno/open-cut-editor) (0 stars and one commit on 2026-12-17; created 2026-12-14) |
| Version tested | commit 0e9e78d |
| License | MIT |
| Agent interface | GUI only: `main.rs` reads no arguments, no HTTP API for editing |
| Paid APIs | None |

## What happened in the test?

- Code review before installing: clean. Points to watch: `scripts/fetch-ffmpeg.mjs` downloads third-party ffmpeg binaries without a checksum; CSP disabled; the shell permission allows any argument to ffmpeg/ffprobe.
- `npm ci --ignore-scripts` (9 s) and `npm run build` worked; `vite preview` served the frontend (`GET /` 200). The editing commands only run inside the Tauri app.
- Building the app needs Rust (`cargo`), which was not installed and could not be installed under the test rules.

## Who is it for?

A person who wants a local vertical-video editor with a GUI may find it useful; that was not tested. For an AI agent, it is not usable.

## Files

- [Run notes](../../runs/Dogiakno_open-cut-editor/notes.md) · [result.json](../../runs/Dogiakno_open-cut-editor/result.json)

[Back to the benchmark](../../README.md)
