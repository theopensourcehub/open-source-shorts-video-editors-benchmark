# Run notes: Dogiakno/open-cut-editor (2026-12-17)

Tool: open-cut-editor ("Open Cut"), commit 0e9e78d (the only commit), created 2026-12-14, 0 stars on the test date. Start 20:41, end 20:42 (CET). Driven by Claude Code.

Result: **GUI only** (no CLI or API; not suitable for agents).

## Security review (before installing)

- Frontend (React/TS, about 60 files): no fetch, XHR, WebSocket, eval or atob. The only URL is a menu link to the repo page.
- Rust (`lib.rs` 1,513 lines, `analysis.rs`, `media_server.rs`): no HTTP client, no reads of sensitive environment variables, no Keychain or `~/.ssh` access. Commands: `media_base`, `probe_media`, `export_timeline`, `cancel_export`, `preview_audio`, `analyze_audio`, `read_subtitle`, `write_subtitle`. `base64` only decodes PNG text layers for export.
- `media_server.rs`: HTTP server on 127.0.0.1 with a random port and token per start.
- `fetch-ffmpeg.mjs` downloads static ffmpeg/ffprobe from `github.com/eugeneware/ffmpeg-static` (release b6.1.1) without a checksum. That is the point to watch: third-party binaries bundled into the app.
- `release.yml` builds with tauri-action into a draft release; nothing odd. No release binary was run (rule: fewer than 100 stars).
- Weak by configuration: CSP null, asset protocol with scope `**`, shell permission with `args: true` for ffmpeg/ffprobe.
- package-lock: 69 packages, all from registry.npmjs.org; only `fsevents` has an install script (installed with `--ignore-scripts`).
- Verdict: clean, no reason to refuse to install the frontend.

## Install and start

- `npm ci --ignore-scripts`: 32 packages, 9 s. `npm run build` (tsc + vite): OK in 0.6 s. `vite preview`: `GET /` -> 200, title "Open Cut". **This is only the frontend, not the app**: the `invoke` calls only work inside Tauri.
- Building the app (`npm run start` / `tauri build`) was **not possible here**: `cargo` and `rustc` are not installed, and installing them with rustup touches `~/.cargo` and the shell config files, which the test rules forbid. Recorded as friction. `fetch-ffmpeg.mjs` was not run either.
- `main.rs` reads no arguments: there is no CLI.

## Agent usability

A GUI desktop editor (timeline, monitor, inspectors). No CLI, API or headless mode: not suitable for agents. The edit was not done with ffmpeg or any other route.

## Cost

$0. No paid providers.
