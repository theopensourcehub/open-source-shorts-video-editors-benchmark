# Can OpenShot make a YouTube Short from a long video? Test results (2026-12-17)

**Partly.** OpenShot's agent CLI (`openshot-qt --cli`) produced a well-framed 39.5-second 9:16 short with readable, synced subtitles, quality **4/5**, at **$0** in **3 + 13 minutes**. But the CLI cannot transcribe: the subtitle text and timings came from the `whisper-cli` bundled with Shotcut. With your own subtitles, it is the cleanest command line for agents in this benchmark.

| | |
|---|---|
| Repo | [OpenShot/openshot-qt](https://github.com/OpenShot/openshot-qt) (6,950 stars on 2026-12-17) |
| Version tested | v4.3.0, official macOS release, x86_64 only, run under Rosetta (commit 9c047ff) |
| License | GPL-3.0-or-later (GitHub shows "Other": the COPYING file is GPL v3 and the README says "version 3 ... or any later version") |
| Agent interface | CLI built for agents: `openshot-qt --cli`, headless sessions, JSON output, `COMMAND help`, dry runs |
| Paid APIs | None |
| Machine | Mac M1 Pro, macOS 14.6 |

## How was it installed?

The official v4.3.0 dmg (315 MB, SHA-256 checked) was mounted read-only and the app copied into a work folder. There is no arm64 build for macOS, so it ran under Rosetta. Building from source (libopenshot + Qt) was not attempted.

## How did the agent drive it?

Commands sent to the headless session of `openshot-qt --cli`, as recorded in the run notes (the profile JSON is abbreviated):

```text
session start
project profile set --json '{... 1080x1920, 30 fps ...}'
file import source.mp4
clip add --layer 1000000 --start 145 --end 184.5
clip set --json '{"scale": 0, "location_x": 0.29}'
edit apply --json @captions-batch.json
project save
export start --preset builtin:youtube_shorts --wait
```

The 20 subtitle lines went in as one batch of `text.add` operations: [captions-batch.json](../../runs/OpenShot_openshot-qt/captions-batch.json). Validation errors were clear (`bold` should be `font_bold`, `align` should be `alignment`, minimum duration one frame) and were fixed with dry runs. Framing took trial and error with `timeline thumbnail`: one unit of `location_x` is (scaled width + canvas)/2 pixels, not a fraction of the canvas.

## What came out?

39.5 s (2:25 to 3:04.5), 1080x1920. The face is well framed; two-line white subtitles with an outline, readable and synced. Export took 266 seconds under Rosetta.

## What failed or was missing?

- **No transcription in the CLI.** Transcription exists only in the GUI. That is why the result is "Partly" (changed from "Yes" on review, 2026-12-17).
- **No face tracking:** fixed offset; the interviewer's foot enters at the edge near the end.
- **x86_64 only on macOS:** slow export under Rosetta (4.5 minutes for 40 seconds).

## Files

- [Run notes](../../runs/OpenShot_openshot-qt/notes.md) · [result.json](../../runs/OpenShot_openshot-qt/result.json) · [log.txt](../../runs/OpenShot_openshot-qt/log.txt)
- [short.osp](../../runs/OpenShot_openshot-qt/short.osp) (the project) · [captions-batch.json](../../runs/OpenShot_openshot-qt/captions-batch.json)

[Back to the benchmark](../../README.md)
