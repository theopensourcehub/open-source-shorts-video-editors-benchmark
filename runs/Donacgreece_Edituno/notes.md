# Run notes: Donacgreece/Edituno (2026-12-17)

Tool: Edituno v0.9.7, commit 127f829 (the only relevant commit, 2026-09-14). 1 star on the test date. Start 20:40, end 20:41 (CET). Driven by Claude Code.

Result: **GUI only** (no CLI or API; not suitable for agents).

License: **PolyForm Noncommercial 1.0.0**. This is not an open source license (it forbids commercial use), although the project presents itself as a free local video editor.

## Security review (before installing)

- Own code: `src/app.ts` (4,775 lines), `src/index.template.html`, `tools/build.mjs`, `tools/build-libav-audio.sh`, `public/sw.js`, the Pages workflow.
- Network: only `api.github.com` and `raw.githubusercontent.com` (Microsoft Fluent emoji) and a PayPal link. Everything else is local `./vendor/...`.
- `new Function(js)` in build.mjs only checks that the compiled JS is valid.
- No base64, no key or Keychain reads, no `postinstall`. The workflow downloads pixi from the official pixijs releases with a SHA-256 check.
- Clean. Installed with `npm install --ignore-scripts`.
- Note: `dist/` is committed with minified third-party bundles (not audited one by one; not used: `npm run build` regenerates `dist/` from `public/vendor`, also committed).

## Install and start

- `npm install --ignore-scripts`: 56 packages, 17 s. `npm run build`: OK ("Built Edituno v0.9.7"). The libav audio engine was not rebuilt (needs Emscripten).
- `python3 -m http.server 4173 -d dist` (the repo's `serve` script): `GET /` -> 200, title "Edituno | Free local video editor". Stopped afterwards.

## Agent usability

A single-file SPA; there is no CLI, API, URL parameters or headless mode (the README only describes interface actions: "Click an object to select it", and so on). Export happens inside the browser (WebCodecs/mediabunny/libav wasm). Under the test rules, GUI only means not suitable: result "GUI only", without doing the edit any other way (ffmpeg was not used for the task).

## Cost

$0. No paid providers (no `osh run`; the app calls no AI API).
