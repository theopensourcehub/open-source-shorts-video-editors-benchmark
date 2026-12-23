# Can Edituno make a YouTube Short with an AI agent? Test results (2026-12-17)

**No: it is a browser editor with no CLI, API or headless mode, and its license is not open source.** Edituno is a local, installable browser editor (PWA) in about 4,800 lines of TypeScript. It builds and serves fine, but an agent could only use it by clicking through the interface, so the edit was not attempted. Result: **GUI only**, $0. License: **PolyForm Noncommercial 1.0.0**, which forbids commercial use and is not an open source license.

| | |
|---|---|
| Repo | [Donacgreece/Edituno](https://github.com/Donacgreece/Edituno) (1 star on 2026-12-17; no activity since 2026-09-14) |
| Version tested | v0.9.7 (commit 127f829) |
| License | **PolyForm-Noncommercial-1.0.0 (not open source)**; GitHub shows "Other" |
| Agent interface | GUI only (browser PWA; no CLI, API, URL parameters or headless mode) |
| Paid APIs | None |

## What happened in the test?

- Code review before installing: clean. Network calls only to the GitHub API and raw.githubusercontent.com (emoji) plus a PayPal donation link. `dist/` is committed with minified third-party bundles.
- `npm install --ignore-scripts` (17 s) and `npm run build` ("Built Edituno v0.9.7") worked; `python3 -m http.server 4173 -d dist` served it (`GET /` 200).
- Export happens inside the browser (WebCodecs, mediabunny, libav wasm); nothing can be called from a script.

## Files

- [Run notes](../../runs/Donacgreece_Edituno/notes.md) · [result.json](../../runs/Donacgreece_Edituno/result.json)

[Back to the benchmark](../../README.md)
