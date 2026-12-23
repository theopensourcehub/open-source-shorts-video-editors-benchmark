# Can OpenShorts make a YouTube Short from a long video? Test results (2026-12-17)

**Yes, and in this test it is the only tool that picked the moments and followed the speaker on its own.** From a 9:40 interview it picked 6 moments of 26 to 55 seconds and was still rendering them in parallel when the run was stopped once the first clip in the 30 to 60 second range was ready. That 49.97-second clip is well framed with large word-by-word subtitles, but it starts and ends mid-sentence. Quality **3/5**, about **$0.01** of Gemini, **1.5 + 22 minutes** on CPU to that clip.

| | |
|---|---|
| Repo | [mutonby/openshorts](https://github.com/mutonby/openshorts) (10,648 stars on 2026-12-17) |
| Version tested | commit 45f3010 |
| License | MIT |
| Agent interface | CLI: `python main.py -i <video> -o <folder>` (documented only in `--help` and CLAUDE.md) |
| Paid APIs | Gemini (`gemini-3.1-flash-lite`) picks the moments; 3 calls per the run notes; OSH recorded 4 Gemini calls that day, $0.01 rounded |
| Machine | Mac M1 Pro, macOS 14.6, models on CPU, no dedicated GPU |

## How was it installed?

`uv venv` with Python 3.11 (Python 3.15 does not work with its torch), then `uv pip install -r requirements.txt --override override.txt`. The pinned mediapipe, numpy and opencv versions are broken and had to be replaced: [override.txt](../../runs/mutonby_openshorts/override.txt). No Docker, no GPU, no keys: the Gemini call went through OSH (see the disclosure in the [README](../../README.md#disclosure)).

## How did the agent drive it?

`osh run -- .venv/bin/python main.py -i source.mp4 -o _out`. No web app or account needed. The repo's `cli/openshorts_cli.py` only talks to a running server, so `main.py` is the practical entry point for an agent.

Pipeline: faster-whisper transcription (about 8 minutes on CPU), scene detection (TransNetV2), Gemini picks moments in 2 passes, mediapipe face tracking reframes each clip to 9:16 (5 to 8 minutes per clip on CPU), and ASS subtitles are burned in word by word with the active word in yellow.

The run was stopped once the 50-second clip was ready: one clip answers the task, and the remaining clips would have taken about 15 more minutes.

## What came out?

49.97 s (465.3 s to 515.2 s of the source), 1080x1920, H.264 + AAC. Framing follows whoever is speaking and switches when the speaker changes. Subtitles are large, 1 to 3 words at a time, synced. No watermark.

## What failed or was missing?

- **Cuts mid-sentence:** clips are contiguous windows (clip 4 ends at 465.34 s, clip 5 starts there), so ours starts with "...constantly trying to pull them in a direction..." and ends with "So the view kind of...".
- **Slow on CPU:** about 22 minutes to the first clip in the 30 to 60 second range for a 9:40 video.
- **Broken pins and Python version:** needs overrides and Python 3.11.
- Without OSH it needs your own `GEMINI_API_KEY`; its `.env.example` also offers `LLM_BASE_URL` for an OpenAI-compatible server (not tested).

## Files

- [Run notes](../../runs/mutonby_openshorts/notes.md) · [result.json](../../runs/mutonby_openshorts/result.json) · [log.txt](../../runs/mutonby_openshorts/log.txt) · [override.txt](../../runs/mutonby_openshorts/override.txt)

[Back to the benchmark](../../README.md)
