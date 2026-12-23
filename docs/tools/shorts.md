# Can Shorts (MarioRodrigues10) make a YouTube Short from a long video? Test results (2026-12-17)

**Yes, but the agent had to choose the segment and the crop.** Through its local API and its bundled Claude Code skill, Shorts produced a 36.8-second 9:16 short with readable, synced subtitles. Quality **2/5** (several visible flaws: the fixed crop cuts the guest after a camera change and the cut starts mid-idea; lowered from 3/5 on 2026-12-23), **$0**, **29 + 6 minutes**. The repo's auto-reframe environment never finished installing, so a fixed crop cut the guest at the edge after a camera change.

| | |
|---|---|
| Repo | [MarioRodrigues10/shorts](https://github.com/MarioRodrigues10/shorts) (11 stars on 2026-12-17, created October 2026) |
| Version tested | commit 4c582ca |
| License | MIT |
| Agent interface | Local HTTP API (`server.py`, port 7377) + the repo's Claude Code skill `shorts-edit`; the CLI `shorts convert` only makes a vertical video without subtitles |
| Paid APIs | None |
| Machine | Mac M1 Pro, macOS 14.6, everything local |

## How was it installed? (29 minutes)

`setup.sh` writes outside the repo folder (`~/.local/bin`, `~/Applications`), so its steps were repeated by hand inside it. Four frictions:

1. No `uv`, and the system Python is 3.15 (it needs 3.10 to 3.12): Python 3.11 was used.
2. The installed `bun` 1.1.29 cannot run vite (`Export named 'hash' not found in module 'crypto'`): the web app was built with Node.
3. Playwright and Firefox, needed by the exporter, are missing from `requirements.txt`: installed by hand.
4. The default transcriber, Phonon-2, fails with recent mlx (`ValueError: [stack] All arrays must have the same shape`): the faster-whisper `small` model was used instead.

`pip install -r requirements-vision.txt` (mediapipe, for auto-reframe) hung twice for more than 20 minutes with no output, so auto-reframe was not tested.

## How did the agent drive it?

It imported and transcribed the video through the API (`/api/media/import`, `/api/media/<id>/transcribe`), read the `shorts-edit` skill (283 lines), wrote a script with `shortslib.Edit` to build a project with captions, and exported with `export.py` (headless Firefox draws the subtitles; 67 seconds). The agent chose 342.0 to 378.8 s from the transcript and a horizontal crop offset.

## What came out?

36.8 s, 1080x1920, burned-in subtitles (Inter font, 3 words per page, active word in yellow) and [captions.srt](../../runs/MarioRodrigues10_shorts/captions.srt). The first shot is well framed.

## What failed or was missing?

- **The repo did not pick the segment or the crop** in this flow; the agent did.
- **Fixed crop:** after the camera changes shot, the guest is cut at the edge (frames at 18 s and 35 s).
- **Starts mid-idea** ("Yeah, complete micro-managed..."), ends on a full sentence.
- Rated **"needs help"** for agents: no human step was needed, but there is no documented command for the task and the install needed four workarounds.

## Files

- [Run notes](../../runs/MarioRodrigues10_shorts/notes.md) · [result.json](../../runs/MarioRodrigues10_shorts/result.json) · [log.txt](../../runs/MarioRodrigues10_shorts/log.txt) · [captions.srt](../../runs/MarioRodrigues10_shorts/captions.srt)

[Back to the benchmark](../../README.md)
