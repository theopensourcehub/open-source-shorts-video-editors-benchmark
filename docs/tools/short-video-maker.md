# Can short-video-maker edit a YouTube Short from your own video? Test results (2026-12-17)

**No: it makes shorts from text, not from a video you give it, and a new user could not start it on the test date.** Its input only accepts text scenes and search terms; it fails at startup without a Pexels API key, and Pexels had paused new key issuance on 2026-12-17. Result: **Does another task**, $0, 1 minute to install. On 2026-12-18 the repository was archived on GitHub.

| | |
|---|---|
| Repo | [gyoridavid/short-video-maker](https://github.com/gyoridavid/short-video-maker) (1,542 stars on 2026-12-17; archived on 2026-12-18) |
| Version tested | commit 42b6ab0 |
| License | MIT |
| Agent interface | REST API (`POST /api/short-video`) and an MCP server; text input only |
| Accounts | Pexels API key (free, but new keys paused on 2026-12-17) |
| Paid APIs | None |

## What does it do?

It builds a short from `scenes: [{text, searchTerms}]`: a Kokoro voice (local text to speech) reads the text, whisper.cpp makes the captions, Pexels provides stock footage and Remotion renders the video. The schema (`src/types/shorts.ts`, `sceneInput`) has no field for your own video, so it cannot turn an interview into a short.

## What happened in the test?

- `pnpm install` (24 s) and `pnpm build` (35 s) worked.
- `node dist/index.js` with an empty `PEXELS_API_KEY` stops at startup: "PEXELS_API_KEY environment variable is missing" (`Config.ensureConfig`). See [log.txt](../../runs/gyoridavid_short-video-maker/log.txt).
- The Pexels API page said "new API key issuance is currently paused" on 2026-12-17, so no key could be requested. Kokoro, whisper.cpp and Remotion were never downloaded, and rendering was not tested.

## When to use it instead

If you want faceless shorts generated from a script with stock footage, and you already have a Pexels key, this is the kind of task it was built for. It was not tested for that task here.

## Files

- [Run notes](../../runs/gyoridavid_short-video-maker/notes.md) · [result.json](../../runs/gyoridavid_short-video-maker/result.json) · [log.txt](../../runs/gyoridavid_short-video-maker/log.txt)

[Back to the benchmark](../../README.md)
