# Can Shotcut make a YouTube Short from a long video? Test results (2026-12-17)

**Yes.** Driven by an AI agent (Claude Code) from the command line, Shotcut turned a 9:40 interview into a 39.5-second 9:16 short with burned-in, synced subtitles. Quality **4/5**, the best of the 10 open source shorts video editors we tested, at **$0** and **10 minutes** (4 to install, 6 to run). The crop is fixed: it does not follow the face.

| | |
|---|---|
| Repo | [mltframework/shotcut](https://github.com/mltframework/shotcut) (15,968 stars on 2026-12-17) |
| Version tested | v26.11.15, official macOS release (commit e47e1f5) |
| License | GPL-3.0 |
| Agent interface | CLI: the `melt` and `whisper-cli` binaries bundled in the release; you write an MLT XML project |
| Paid APIs | None |
| Machine | Mac M1 Pro, macOS 14.6; Shotcut's bundled whisper-cli used the Mac's integrated GPU (Metal), no dedicated GPU |

## How was it installed?

The official dmg (211 MB, SHA-256 checked against `sha256sums.txt`) was mounted read-only and `Shotcut.app` copied into a work folder. Inside `Shotcut.app/Contents/MacOS` are `melt` 7.43.0 (the MLT engine), `whisper-cli`, `ffmpeg` and `ffprobe`. The Whisper model `ggml-base.en.bin` (148 MB) came from Hugging Face, the same file Shotcut's own transcription feature downloads. Building from source was not attempted.

## How did the agent drive it?

1. Transcribe with the bundled Whisper, using the same arguments as Shotcut's transcription job (about 46 seconds of wall time for the 9:40 video; whisper-cli itself reported 26.7 s, see [log.txt](../../runs/mltframework_shotcut/log.txt)):
   `whisper-cli --output-srt --max-len 42 --split-on-word` with `ggml-base.en`.
2. Pick a segment from the transcript: 2:25.0 to 3:04.5, a full answer by the interviewee.
3. Write [short.mlt](../../runs/mltframework_shotcut/short.mlt): profile `vertical_hd_30` (1080x1920), a `crop` filter (607x1080 from x=110), `resize` and a `subtitle` filter with the SRT.
4. Render: `melt short.mlt -consumer avformat:output.mp4 vcodec=libx264 acodec=aac crf=20` (about 2 seconds).

## What came out?

![Shotcut's output at 0:20: the interviewee centred from the waist up, with a white subtitle line reading "was the ranch house, at that time it was".](../../assets/shotcut-output-frame.jpg)

*Shotcut's output at 0:20. Source video by Sandy Viteri, CC BY ([attribution](../../assets/ATTRIBUTION.md)).*

39.5 s, 1080x1920, AAC audio, subtitles synced. The cut starts and ends on a full sentence.

## What failed or was missing?

- **No face tracking:** a fixed crop. If the speaker moves she ends up slightly off-centre.
- **Subtitles a little small and low** on the frame.
- **No high-level command:** you write MLT XML. The first render was a single frame, because a `<producer>` without `length`/`out` makes MLT shorten the playlist; setting `length`, `eof=pause` and in/out fixed it.
- Shotcut's MCP scripting API exists but is experimental and needs the GUI open; it was not used.

## Files

- [Run notes](../../runs/mltframework_shotcut/notes.md) · [result.json](../../runs/mltframework_shotcut/result.json)
- [short.mlt](../../runs/mltframework_shotcut/short.mlt) · [full.srt](../../runs/mltframework_shotcut/full.srt) (the whole transcript)

[Back to the benchmark](../../README.md)
