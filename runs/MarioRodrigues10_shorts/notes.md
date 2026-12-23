# Run notes: MarioRodrigues10/shorts (2026-12-17)

Tool: Shorts by MarioRodrigues10, commit 4c582ca (repo created in October 2026; 11 stars on the test date). Machine: Mac M1 Pro, macOS 14.6, everything local. Cost $0. Driven by Claude Code.

## Security review (before installing)

- Reviewed `scripts/setup.sh`, `shorts` (CLI), `server.py` and the scripts of the skills in `.claude/skills/*/scripts`. Searched for `base64`, `eval(`, `exec(`, `.ssh`, `keychain`: nothing.
- Downloads: mediapipe model files, open source fonts, PyPI packages and bun/npm. No release binaries.
- `setup.sh` writes outside the repo folder (a symlink in `~/.local/bin/shorts` and `~/Applications/Shorts.command`). **It was not run**: its steps were repeated by hand inside the folder. The AWS code (skill `shorts-schedule`) only runs on request; not touched.
- Server data (`~/.local/share/shorts-studio`) and config (`~/.config/shorts-studio`) were redirected into the repo folder with `XDG_DATA_HOME` / `XDG_CONFIG_HOME`.
- Result: nothing suspicious.

## CLI/API for an agent, or GUI only?

It has both, but the CLI is short:
- `shorts convert FILE` only converts to 1080x1920 H.264 at -14 LUFS with a blurred background: **no subtitles and no crop**, so it does not do the task.
- The local server (`server.py`, port 7377) exposes an HTTP API (`/api/media/import`, `/api/media/<id>/transcribe`, `/api/projects`, ...). The edit + subtitle + export flow is not documented as an API: the repo does it with a **Claude Code skill** (`.claude/skills/shorts-edit`) with Python scripts (`shortslib.py`, `export.py`). Export runs through **headless Firefox** (Playwright), which draws the subtitles as PNG.
- That path was used: the import and transcription API, `shortslib.Edit` to build the project with subtitles and `export.py` to export. It works without a mouse, but you have to read the skill (283 lines) and write your own script.

## What failed (frictions)

1. **No `uv`** on the machine: `setup.sh` needs `uv` or `python3` 3.10 to 3.12; the system `python3` is 3.15. `python3.11` was used by hand.
2. **bun 1.1.29** (the installed one) cannot run vite: `Export named 'hash' not found in module 'crypto'`. The web app was built with `node`.
3. **Playwright is not in `requirements.txt`**: `export.py` needs it (README: `pip install playwright pillow && playwright install firefox`). Installed by hand.
4. **Phonon-2 (the default transcriber) fails** with `fermion-research 0.2.22` + `mlx 0.32.5` (unpinned dependencies): `ValueError: [stack] All arrays must have the same shape`. Fix inside the repo: choose another model (`"model": "small"`, faster-whisper).
5. With the model in `~/.cache/huggingface`, the server forces `HF_HUB_OFFLINE=1` and looks there; with a different `HF_HOME` it fails. This only happened because the folder was isolated.
6. **`.venv-vision` did not install**: `pip install -r requirements-vision.txt` hung twice (0% CPU, more than 20 minutes) with no output. So **auto-reframe** (`vision.py`, mediapipe), which would follow the person in a 9:16, **was not tested**.
7. The exporter writes to `~/Videos/Shorts/Exports` by default (outside the folder). The result was copied and that folder, created by this run, deleted.

## Result

- Output: 1080x1920, 36.8 s, burned-in subtitles (Inter font, 3 words per page, active word in yellow) and [captions.srt](captions.srt).
- The agent chose the segment (342.0 to 378.8 s, from the transcript: an answer by the guest that ends on a full sentence) and the horizontal crop offset (`x=-1`). **The repo does not pick or crop on its own in this flow**: segment and framing were decided by the agent with the repo's tools (the Claude Code skill exists for this, but needs the agent's judgement).
- Quality **2/5** (lowered from 3/5 on 2026-12-23 before publication: several visible flaws): readable, synced subtitles; the first shot is well framed (the guest facing the camera, head and hands). But the camera changes shot mid-clip and, with a fixed crop, the guest is cut at the edge in later shots (frames at 18 s and 35 s). It starts with "Yeah, complete micro-managed..." (no context, not the start of an idea). It ends on a full sentence. Auto-reframe would likely have helped, but it could not be installed.
- A first version cropped the wrong person (the interviewer, not the guest) because the agent misread the framing; it was discarded and does not count.

## Times

- Install (URL to working tool): 20:38 to 21:07, about 29 min, of which about 10 min were proxy creation, the failed transcription and the retry with Whisper.
- Run (build the project and export): 21:11 to 21:13 plus writing the script, 6 min recorded; the export itself took 67 s.
- Total about 35 min (limit 45).

## Agent usability: "Needs help"

No human step was needed, but there is no documented command for the task: the agent had to read the skill, write its own script against the local API, choose the segment and crop, and work around four install problems.

## Cost

$0. No paid providers (`osh scan`: none). `osh run` was not used. `osh usage` shows no line for this folder.

## Files

- [captions.srt](captions.srt): the subtitles of the 36.8 s output.
- [log.txt](log.txt): timeline of the install and run.
