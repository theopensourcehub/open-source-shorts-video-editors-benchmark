# Run notes: mutonby/openshorts (2026-12-17)

Tool: OpenShorts, commit 45f3010. Machine: Mac M1 Pro, macOS 14.6, models on CPU, no dedicated GPU. Driven by Claude Code.

## Security review (before installing)

Searched all Python and shell code for `base64`, `exec`, `eval`, `pickle`, `curl | sh`, `~/.ssh` and the Keychain. Only a `b64decode` in `scene_detection.py` (decodes a frame, harmless) and a NodeSource `curl | bash` in the `Dockerfile` (the official Node repo; not used). No install scripts (`setup.py`, `postinstall`), no key reads, no traffic to servers unrelated to the task. The repo is large (about 42,000 lines of Python) and was not read in full. Note: `bin/ffmpeg` is committed in the repo (not used; system ffmpeg was used). MIT license.

## Steps

1. Clone (no hooks) and `osh scan .`: no default provider detected. Optional: Gemini (the moment picker), ElevenLabs, fal, xAI; OSH covers all four. Gemini is the only one used for this task. 20:38.
2. Install (20:38 to 20:40, 1.5 min): `uv venv` with Python 3.11 (the system Python is 3.15 and torch 2.11 does not support it reliably) and `uv pip install -r requirements.txt` with an `--override` file replacing the broken pinned versions: [override.txt](override.txt) (the same overrides as an earlier OSH run of this repo on 2026-12-12; this time it was not retried without them, and the Python 3.11 interpreter from that run was reused, which may have shortened the install). No Docker, no GPU, no keys.
3. Run: `osh run -- .venv/bin/python main.py -i source.mp4 -o _out`. `main.py` is the repo's processor (the one its server launches per job); the web app and accounts are not needed. There is no "official" local CLI: `cli/openshorts_cli.py` only talks to a running server and asks for `OPENSHORTS_API_URL`, so the `main.py` entry point with `-i` and `-o` (listed in its `--help`) was used.
4. Pipeline: faster-whisper transcribes (about 8 min on CPU), PySceneDetect/TransNetV2, Gemini (`gemini-3.1-flash-lite`, 2 passes, 3 calls) picks 6 moments of 26 to 55 s, vertical reframe with face tracking (mediapipe, 5 to 8 min per clip on CPU) and word-by-word ASS subtitles burned in, with the active word in yellow.
5. At 21:01 clip 5 was ready (50 s, 1080x1920, with subtitles) and others were finishing: the tool processes the clips in parallel (its log shows 4 reframes totalling about 1,600 s that ended within about 810 s). The rest would have taken several more minutes; **the run was stopped at 21:03** (`pkill`) because one clip answers the task. That is why `osh run` did not print its final summary.

## Result

- Output: clip 5 (465.3 s to 515.2 s of the source), 1080x1920, 49.97 s, H.264 + AAC, with subtitles.
- Frames (3 s, 25 s, 46 s): the interviewee is centred and well sized in all three; at 25 s it switches to the other person when the speaker changes (it follows whoever speaks). Subtitles large, 1 to 3 words, readable, synced. No watermark.
- Visible flaw: clips are contiguous windows (clip 4 ends at 465.34 s and clip 5 starts there), so it **starts mid-sentence** ("...constantly trying to pull them in a direction...") and **ends mid-sentence** ("So the view kind of..."; the sentence goes on until 519 s). Hence 3/5.
- Clip 1 (25.8 s, outside the 30 to 60 s range) was also ready; others were still rendering. Only clip 5 was reviewed closely.

## Cost

Gemini `gemini-3.1-flash-lite`, 3 moment-picker calls in the tool's output (the $0.00515 figure first noted here is not in the kept log and is not used). `osh usage` showed 4 Gemini calls that day and $0.01 (rounded); there is no per-folder breakdown because the `osh run` summary did not print after the process was stopped. Well under the $0.10 cap.

## Frictions

- Broken pinned dependencies (mediapipe, numpy, opencv): they must be overridden.
- The system Python 3.15 does not work; you need 3.11.
- Transcription and reframing are slow on CPU: about 22 minutes to the first clip in the 30 to 60 s range (50 s) from a 9:40 video.
- The main product is a Docker web app; the entry point for an agent is `main.py` on the command line or the server with its API/CLI. `main.py` is not documented as a first-class CLI (only in CLAUDE.md and `--help`).

## Files

- [override.txt](override.txt): the version overrides (reconstructed from these notes).
- [log.txt](log.txt): trimmed install and run log.
