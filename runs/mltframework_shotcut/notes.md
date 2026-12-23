# Run notes: mltframework/shotcut (2026-12-17)

Tool: Shotcut v26.11.15 (commit e47e1f5). Start 20:38, end 20:49. Machine: Mac M1 Pro, macOS 14.6; Shotcut's bundled whisper-cli used the Mac's integrated GPU (Metal), no dedicated GPU. Cost $0 (no paid APIs). Driven by Claude Code.

## Command line path

- Shotcut is a GUI editor, but its macOS release (`Shotcut.app/Contents/MacOS`) ships `melt` 7.43.0, `ffmpeg`, `whisper-cli` and `ffprobe`. `docs/src/scripting-api.html.in` also describes an experimental (proof of concept) scripting and MCP API inside the GUI; it was not needed.
- There is no high-level Shotcut CLI: the path is to write an MLT XML project and render it with `melt`.

## Steps

1. Security review (see `result.json`). `osh scan`: no paid providers.
2. Building from source (Qt6 + MLT + ffmpeg) is not reasonable in 45 minutes. Downloaded the official dmg (v26.11.15, SHA-256 equal to `sha256sums.txt`), mounted it read-only, copied `Shotcut.app` into the work folder and unmounted it. Nothing installed in /Applications.
3. Whisper model `ggml-base.en.bin` from Hugging Face (URL and SHA-256 taken from `src/qml/extensions/whispermodel.qml`).
4. Audio to 16 kHz WAV with the app's own ffmpeg (what Shotcut's transcription job does), then `whisper-cli --output-srt --max-len 42 --split-on-word` (the same arguments as `src/jobs/whisperjob.cpp`). About 46 s of wall time for the 9:40 video (whisper-cli reported 26.7 s; it ran on the integrated GPU through Metal, see [log.txt](log.txt), which is melt's render progress followed by Whisper's timings). Output: [full.srt](full.srt).
5. Picked 2:25.0 to 3:04.5 from the SRT (the interviewee speaks; starts and ends on a full sentence). Looked at a source frame to see that she sits on the left (x 250 to 680).
6. [short.mlt](short.mlt): profile `vertical_hd_30` (1080x1920), filters `crop` (607x1080 from x=110), `resize` 1080x1920 and `subtitle` with the full SRT.
7. `melt short.mlt -consumer avformat:output.mp4 vcodec=libx264 acodec=aac crf=20`. Renders in about 2 s.

## What failed

- First attempt: a one-frame video ("finished processing 1 frames"). A `<producer>` without `length`/`out` makes MLT shorten the playlist. Fixed with `length`, `eof=pause`, the producer's in/out and the playlist entry with in=4350 out=5534.
- The `subtitle` filter uses the source's absolute position, so the full SRT worked without shifting timings.

## Result

39.5 s, 1080x1920, AAC audio, burned-in and synced subtitles. Quality 4/5: fixed crop with no face tracking; subtitles a little small.

## Use of ffmpeg

Only the app's bundled ffmpeg was used, to extract the WAV for Whisper and frames for scoring. The edit (cut, crop, scale, subtitles, encoding) was done by melt.

## Files

- [short.mlt](short.mlt): the project. Paths were made relative for this repo: it expects the source video at `input/source.mp4` in the repo root (see [docs/reproduce.md](../../docs/reproduce.md)).
- [full.srt](full.srt): the whisper-cli transcript of the whole source video.
- The output video is not in the repo (size); frames are in [assets/](../../assets/ATTRIBUTION.md).
