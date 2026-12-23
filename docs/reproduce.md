# How to reproduce the shorts video editor benchmark

You can repeat any run with an AI agent (Claude Code, or any coding agent that can run shell commands) or by hand. Expect your numbers to differ: tools change fast, and times depend on the machine.

## 1. Get the input video

Download *High Performing Organization | Successful Entrepreneur Interview* by Sandy Viteri (https://www.youtube.com/watch?v=2UxCiWEK5VY, CC BY) and save it as `input/source.mp4` in this repo. Details: [input/README.md](../input/README.md). The Shotcut and OpenShot projects in `runs/` point at that path.

## 2. Instructions the agent got

Give the agent the repo URL, the video path and this task, plus the rules below:

> From `input/source.mp4` (a 9:40, 1920x1080 interview, CC BY), produce **with the repo** a **vertical 9:16** video of **30 to 60 s** with **subtitles**, ready for YouTube Shorts. The repo has to do it. You may use ffmpeg to check the result (duration, size) or to prepare the input if the repo asks for it, but never to do the task yourself.

Rules used in the test:

- Clone and install in a new, empty folder; nothing outside it.
- Review the code before installing (install scripts, obfuscated code, odd downloads, key reads, unrelated network traffic). If anything is suspicious, do not run it.
- No `sudo`, no system-wide installs, no Homebrew, no changes to shell config, `~/.ssh` or the Keychain. Already installed tools (ffmpeg, node, python3, uv, pnpm, Docker) may be used.
- Do not run release binaries from repos with fewer than 100 stars; build from source if reasonable.
- Use only what the repo offers: its CLI, API, MCP server or scripts. If there is only a GUI, check that it starts, record "GUI only", and do not do the edit by other means.
- Limits: 45 minutes and $0.10 of paid APIs per repo; at most one full paid run plus one retry. Use a local model when the repo supports one.
- Record: install and run start/end times, cost per provider, paid APIs, accounts needed, human interventions, the security review, and a `result.json` like the ones in `runs/`.

## 3. Commands per tool

| Tool | What to run | Files |
|---|---|---|
| Shotcut | From the macOS release: `whisper-cli --output-srt --max-len 42 --split-on-word` with `ggml-base.en` on a 16 kHz WAV of the source, then `melt short.mlt -consumer avformat:output.mp4 vcodec=libx264 acodec=aac crf=20` | [short.mlt](../runs/mltframework_shotcut/short.mlt), [full.srt](../runs/mltframework_shotcut/full.srt) |
| OpenShorts | `uv pip install -r requirements.txt --override override.txt` (Python 3.11), then `python main.py -i input/source.mp4 -o _out` with `GEMINI_API_KEY` set | [override.txt](../runs/mutonby_openshorts/override.txt) |
| Drift | Start `drift --headless` with MCP over HTTP (on macOS older than 26: the Linux AppImage in Docker), then call `install_addons`, `set_project_setup`, `import_media`, `place_clip`, `set_trim`, `generate_subtitles`, `detect_faces`, `auto_reframe` or `set_clip_crop`, `export_video` | [start-container.sh](../runs/CutWire-Studios_Drift/start-container.sh), [mcp-client.py](../runs/CutWire-Studios_Drift/mcp-client.py) |
| Shorts (MarioRodrigues10) | Start `server.py`, import and transcribe through `/api/media/import` and `/api/media/<id>/transcribe` (model `small`), build the project with `shortslib.Edit` as the repo's `shorts-edit` skill describes, export with `export.py` | [captions.srt](../runs/MarioRodrigues10_shorts/captions.srt), [notes](../runs/MarioRodrigues10_shorts/notes.md) |
| OpenShot | `openshot-qt --cli`: `session start`, `project profile set`, `file import`, `clip add --start 145 --end 184.5`, `clip set`, `edit apply --json @captions-batch.json`, `export start --preset builtin:youtube_shorts --wait`. Subtitle text must come from elsewhere (we used Shotcut's `full.srt`) | [short.osp](../runs/OpenShot_openshot-qt/short.osp), [captions-batch.json](../runs/OpenShot_openshot-qt/captions-batch.json) |
| short-video-maker | `pnpm install && pnpm build && node dist/index.js` (needs `PEXELS_API_KEY`; takes text only) | [log.txt](../runs/gyoridavid_short-video-maker/log.txt) |
| yt-shorts-generator | `go build`, run the server, `curl /addChannel?username=<channel>` (needs `YOUTUBE_API_KEY`; takes a channel only) | [log.txt](../runs/0xivanov_yt-shorts-generator/log.txt) |
| OpenCut | `bun install && bun run dev` in `apps/web`; `/editor` shows "Coming soon" | [notes](../runs/OpenCut-app_OpenCut/notes.md) |
| open-cut-editor | `npm ci --ignore-scripts && npm run build`; the app itself needs Rust and is GUI only | [notes](../runs/Dogiakno_open-cut-editor/notes.md) |
| Edituno | `npm install --ignore-scripts && npm run build`, serve `dist/`; GUI only | [notes](../runs/Donacgreece_Edituno/notes.md) |

The Shotcut and OpenShot project files use relative paths (`../../input/source.mp4`, and `full.srt` next to `short.mlt`); if your build of melt or OpenShot does not resolve them, replace them with absolute paths. These two files were not re-rendered from this repo after the paths were changed.

Full step-by-step notes are in each `runs/<owner>_<repo>/notes.md`, linked from the [tool pages](../README.md#individual-video-editor-test-results).

## 4. Score the output

1. Check the format: `scripts/score-frames.sh output.mp4 frames/` prints width, height and duration, and saves 3 frames (start, middle, end).
2. Result: Yes only if it is 9:16, 30 to 60 s, with subtitles, and the tool did the edit.
3. Quality: apply the 1 to 5 rubric in [methodology.md](methodology.md#2-quality-1-to-5) to the frames and the subtitles (framing, sync and legibility, whether the cut starts and ends on an idea).
4. Write `runs/<owner>_<repo>/result.json` with the same fields, then rebuild the tables: `python3 scripts/build-results.py .`

## 5. Share a new result

If you re-run a tool and get a different result, open an issue with your `result.json`, the tool version and your machine. Updated runs are added with their date; old ones are kept.

[Back to the benchmark](../README.md)
