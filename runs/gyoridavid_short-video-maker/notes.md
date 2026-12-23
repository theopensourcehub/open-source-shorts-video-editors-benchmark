# Run notes: gyoridavid/short-video-maker (2026-12-17)

Tool: short-video-maker, commit 42b6ab0 (2026-12-01). Machine: Mac M1 Pro, macOS 14.6. Driven by Claude Code.

Result: **Does another task** (and it does not start without a Pexels key).

## Security review (before installing)

- `package.json` has no `postinstall`, `preinstall` or `prepare`. `src/scripts/install.ts` only downloads Kokoro, Remotion's browser and whisper.cpp (it runs in Docker).
- Searched `src` for `base64`, `eval(`, `.ssh`, `keychain`: only a legitimate `base64` in `FFmpeg.ts` (encodes audio for Remotion). No traffic to servers unrelated to the task (only `api.pexels.com`).
- Nothing suspicious. pnpm 10 did not run the dependencies' build scripts.

## What the tool does

It creates a short **from text**: the REST API (`POST /api/short-video`) and the MCP tool take `scenes: [{text, searchTerms}]` and a `config` (voice, music, orientation, caption position). It narrates with Kokoro (local TTS), adds subtitles with whisper.cpp, finds footage on **Pexels** and renders with Remotion. There is no field for your own video: the schema (`src/types/shorts.ts`, `sceneInput`) only accepts `text` and `searchTerms`. **It cannot take `source.mp4`**, so the result is "Does another task".

## Steps

1. Cloned with `core.hooksPath=/dev/null`; `osh scan`: Pexels (free, own account) by default, no paid provider.
2. `pnpm install` (24 s) and `pnpm build` (35 s): fine.
3. `osh run -- node dist/index.js` with an empty `PEXELS_API_KEY`: **it does not start**. `Config.ensureConfig` throws "PEXELS_API_KEY environment variable is missing". It fails hard at startup, not only when searching for footage.
4. Pexels paused new API key issuance (2026-12-17: the Pexels API page said "new API key issuance is currently paused"), so a new user cannot start it today. No key was requested or set.

## Result

- Result: **Does another task**.
- Cost: $0.00 (0 calls through OSH).
- No human intervention could help: the key cannot be obtained.
- Kokoro, whisper.cpp and the Remotion browser were not downloaded (the program stops before). The actual rendering was not tested.

## After the test

On 2026-12-18 the GitHub repository was archived (read only).

## Files

- [log.txt](log.txt): trimmed install and startup log.
