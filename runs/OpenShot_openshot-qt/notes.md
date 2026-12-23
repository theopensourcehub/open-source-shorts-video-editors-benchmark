# Run notes: OpenShot/openshot-qt (2026-12-17)

Tool: OpenShot v4.3.0 (commit 9c047ff). Start 20:45, end 21:00. Machine: Mac M1 Pro, macOS 14.6, local. Cost $0. Driven by Claude Code.

Result: **Partly**. Changed from Yes on review (2026-12-17) because the CLI does not transcribe.

## Scriptable path

- `src/cli.py` + `doc/agent_cli.rst`: an "agent-first" CLI (`openshot-qt --cli ...`), persistent headless session, JSON output, help per command (`COMMAND help`).
- Official release v4.3.0 for macOS (x86_64 only, dmg 315 MB, SHA-256 correct): mounted read-only, `.app` copied into the work folder, not installed. Runs under Rosetta (already present). Binary: `Contents/MacOS/openshot-qt --cli`.
- `osh scan`: no paid providers. Not built from source (libopenshot + Qt: too much for 45 minutes).

## Steps

1. `session start` (headless).
2. `project profile set --json` with 1080x1920 at 30 fps (it matched the installed profile `builtin:01080x1920p0030_09-16`).
3. `file import source.mp4`; `clip add --layer 1000000 --start 145 --end 184.5`.
4. `clip set --json '{"scale":0,"location_x":...}'`. Framing by trial and error with `timeline thumbnail`: `location_x` ranges over ±1 but one unit equals (scaled width + canvas)/2 pixels, not a fraction of the canvas; the first value (-0.8) left half the frame black and 0.8 the other side. Final value 0.29.
5. Subtitles: `edit apply --json @captions-batch.json` (20 `text.add` on layer 2000000, `place: bottom`, 64 px bold white with a black outline). Clear validation errors, fixed in 3 passes with dry runs: `bold` -> `font_bold`, `align` -> `alignment`, minimum duration of one frame. File: [captions-batch.json](captions-batch.json).
6. `project save` ([short.osp](short.osp)) and `export start --preset builtin:youtube_shorts --wait`. 266 s for 39.5 s under Rosetta; 1185/1185 frames.

## Important limit

- The CLI has no transcription command (no whisper or transcribe in `src/cli.py` or `src/classes/agent`; transcription exists only as a GUI feature). The subtitle text and timings came from the SRT made by the `whisper-cli` bundled with Shotcut on the same video ([../mltframework_shotcut/full.srt](../mltframework_shotcut/full.srt)). So OpenShot placed, styled and burned in the subtitles, but did not generate them.
- System ffmpeg was used only to extract frames for scoring.

## Result

39.5 s (2:25 to 3:04.5), 1080x1920, subtitles synced. Quality 4/5: face well framed with a zoomed crop and fixed offset, no tracking; the interviewer's foot enters at the edge near the end.

## Files

- [short.osp](short.osp): the OpenShot project. It points at `../../input/source.mp4`, so it expects the source video at `input/source.mp4` in the repo root.
- [captions-batch.json](captions-batch.json): the 20 `text.add` operations.
- [log.txt](log.txt): command summary and export timing.
