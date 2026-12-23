# Best Open Source Short-Form Video Editors — 10 GitHub Projects Tested

We evaluated 10 GitHub projects that come up in searches for open source shorts and short-form video editors. The task: turn the same 10-minute video into a 30 to 60 second vertical 9:16 short with subtitles for YouTube Shorts, TikTok and Instagram Reels.

## Key findings (December 2026)

- **Best result: Shotcut.** 4/5 quality, $0 in API costs, 10 minutes including setup. The agent picked the segment from Shotcut's bundled Whisper transcript; Shotcut's `melt` rendered it.
- **Best for automatic highlight detection: OpenShorts.** 3/5 quality, about $0.01 in API costs. The only tool tested that selected the highlights itself.
- **Best CLI if you bring the subtitles: OpenShot.** 4/5 quality, but it needs external transcription.
- **4 completed the task, 1 partly completed it and 5 did not meet the requirements of this automated workflow:** 2 solve a different task, 1 had no working editor in the version tested and 2 need a graphical interface.

## How we tested

Same source video, same hardware, evaluation criteria and quality rubric defined before running, same time and API budget. One run per tool, CPU only, all on 2026-12-17. Several runs overlapped on the same machine, so the minutes are indicative, not a speed benchmark. An AI agent operated each tool only through what it offers to programs (command line, API, MCP server or scripts), so a tool that needs a graphical interface does not meet this workflow.

## Verify the results

- [Run notes, trimmed logs and project files of every run](runs/) (output videos are not stored)
- [The 15 frames used to score quality](assets/scoring/) (start, middle and end of each output)
- [Visual output comparison](assets/five-outputs-side-by-side.jpg)
- [Reproduction steps](docs/reproduce.md)
- [Raw benchmark data](results/results.json) ([CSV](results/results.csv))
- [Evaluation methodology](docs/methodology.md)

Conducted by The Open Source Hub. None of the evaluated projects belongs to us.

## TL;DR: which tool for which need

- **Command line, no paid API:** Shotcut (its release bundles `melt` and `whisper-cli`) or OpenShot (`openshot-qt --cli`, subtitles from elsewhere).
- **Automatic highlights from a long video:** OpenShorts (Gemini picks the moments, face tracking reframes, several clips per video).
- **An MCP server an agent can call:** Drift (`drift --headless`).
- **A local CapCut-style editor with auto captions and a Claude Code skill:** Shorts by MarioRodrigues10.
- **Not for this automated workflow:** short-video-maker (text to video), yt-shorts-generator (takes a YouTube channel, not a file), OpenCut (being rewritten), open-cut-editor and Edituno (graphical interface only).

## Open Source Short-Form Video Editors Compared

| Tool | Result | Quality | Setup + run | API cost | Paid APIs | Agent interface | License | Version tested |
|---|---|---|---|---|---|---|---|---|
| [Shotcut](https://github.com/mltframework/shotcut) | Yes | 4/5 | 4 + 6 min | $0 | none | CLI (melt + whisper-cli) | GPL-3.0 | v26.11.15 |
| [OpenShorts](https://github.com/mutonby/openshorts) | Yes | 3/5 | 1.5 + 22 min | ~$0.01 | Gemini | CLI (main.py) | MIT | 45f3010 |
| [Drift](https://github.com/CutWire-Studios/Drift) | Yes | 2/5 | 26 + 5 min | $0 | none | MCP (headless) | GPL-3.0 | v0.9.4 |
| [Shorts](https://github.com/MarioRodrigues10/shorts) | Yes | 2/5 | 29 + 6 min | $0 | none | Local API + Claude Code skill | MIT | 4c582ca |
| [OpenShot](https://github.com/OpenShot/openshot-qt) | Partly | 4/5 | 3 + 13 min | $0 | none | CLI for agents (JSON) | GPL-3.0-or-later | v4.3.0 |
| [short-video-maker](https://github.com/gyoridavid/short-video-maker) | Does another task | n/a | 1 + 0 min | $0 | none (needs Pexels key) | REST API + MCP | MIT | 42b6ab0 |
| [yt-shorts-generator](https://github.com/0xivanov/yt-shorts-generator) | Does another task | n/a | 1 + 0 min | $0 | OpenAI (not reached) | HTTP API | No license | f232b95 |
| [OpenCut](https://github.com/OpenCut-app/OpenCut) | No editor in version tested | n/a | 1 + 0 min | $0 | none | None yet | MIT | e668010 |
| [open-cut-editor](https://github.com/Dogiakno/open-cut-editor) | GUI only | n/a | 1 + 0 min | $0 | none | GUI only | MIT | 0e9e78d |
| [Edituno](https://github.com/Donacgreece/Edituno) | GUI only | n/a | 1 + 0 min | $0 | none | GUI only | PolyForm Noncommercial (not open source) | v0.9.7 |

"Yes" means the tool itself made a 9:16 video of 30 to 60 seconds with subtitles from the source video. API cost counts only paid API calls; machine time is in the minutes column (install + run on a Mac M1 Pro, every model on CPU). Versions are the release or commit tested on 2026-12-17. OpenShorts' install reused a Python 3.11 interpreter from an earlier run; about 10 of Shorts' 29 install minutes were importing and transcribing the video.

## Video Output Comparison — Same Input Video

![Five vertical frames side by side, each taken 30 seconds into the output of Shotcut, OpenShorts, Drift, Shorts and OpenShot. Each shows the interviewee in a 9:16 crop with burned-in subtitles; the Shorts frame cuts her at the right edge.](assets/five-outputs-side-by-side.jpg)

*The five outputs at 0:30. Shotcut, Drift and OpenShot used the same segment; OpenShorts chose its own, and for Shorts the agent picked another. Source video: [High Performing Organization | Successful Entrepreneur Interview](https://www.youtube.com/watch?v=2UxCiWEK5VY), by Sandy Viteri (YouTube), licensed CC BY ([attribution](assets/ATTRIBUTION.md)).*

## Methodology

The input is a 9:40, 1920x1080 interview with two people and camera changes, licensed CC BY. Claude Code got each repo URL, the video and the task, reviewed the code for security, installed the tool in a fresh folder and used only what the tool offers; it did not edit by hand around a graphical interface. Each tool had 45 minutes and $0.10 of paid APIs. Quality was scored 1 to 5 by the agent that ran each tool, from three frames (start, middle, end) and the subtitles, then checked against the frames in a second review; no human rater. The rubric was fixed before any run (5 = publish as is, 3 = usable with one visible flaw, 2 = several visible flaws). Details: [methodology](docs/methodology.md) · [how to reproduce](docs/reproduce.md).

## Disclosure

The tests were run by The Open Source Hub (OSH) on 2026-12-17. OSH is a gateway for paid AI APIs: tools call providers through it without their own keys. The only paid calls were OpenShorts' Gemini calls (about $0.01), paid through OSH. None of the 10 tools is ours.

## Frequently asked questions

**What is the best open source short-form video editor?**
In this test, Shotcut: 4/5, $0 in API costs, 10 minutes including setup, with an AI agent choosing the segment and writing the MLT project. OpenShot matched its quality but needs external subtitles; for automatic highlights, see OpenShorts.

**What is the best open source editor for YouTube Shorts?**
Shotcut for the result. OpenShot's command line has a built-in YouTube Shorts preset (`builtin:youtube_shorts`), but no transcription.

**Which open source video editors work for TikTok and Instagram Reels?**
The five that finished export 9:16 videos of 30 to 60 seconds, a format TikTok and Reels accept as well as YouTube Shorts.

**How can I turn a long video into a short automatically?**
With OpenShorts: it picks the moments, follows the speaker and burns in word-by-word subtitles. Its first 50-second clip took about 22 minutes on CPU and $0.01 of Gemini; clips can start and end mid-sentence.

**Which open source tool finds highlights automatically?**
Only OpenShorts in this test. yt-shorts-generator also picks a segment, but only from a YouTube channel's latest upload, and it did not get that far here.

**What is the best open source shorts generator?**
From a long video, OpenShorts. Text-to-video generators were not tested: short-video-maker, the only one in the list, could not start without a Pexels key.

**Can I create shorts without paid APIs or a GPU?**
Yes. Shotcut, Drift, Shorts and OpenShot finished with $0 in API costs and local Whisper transcription, and every run was on CPU (Mac M1 Pro).

**Which video editors can AI agents operate?**
Command line: Shotcut (`melt`), OpenShot (`--cli`) and OpenShorts (`main.py`). MCP server: Drift. Local API plus a Claude Code skill: Shorts. open-cut-editor and Edituno only have a graphical interface.

**Which open source video editors generate captions automatically?**
Shotcut (bundled `whisper-cli`), OpenShorts (faster-whisper), Drift (local Whisper) and Shorts. OpenShot's command line has no transcription.

**What is the difference between Shotcut and OpenShorts for short-form video?**
Shotcut renders the segment you or an agent choose (4/5, $0). OpenShorts picks the moments itself and follows the speaker (3/5, about $0.01, slower on CPU).

## Individual Video Editor Test Results

### Shotcut: best short of the test, $0, command line

**Yes · 4/5 · $0 · 4 + 6 min · v26.11.15 · CLI (melt + whisper-cli).** The macOS release bundles `melt`, `whisper-cli` and `ffmpeg`; the agent transcribed, picked a segment, wrote an MLT XML project with a fixed crop and burned-in subtitles, and rendered it. Synced subtitles and a cut on full sentences; no face tracking, small subtitles, no high-level command. [Full test notes](docs/tools/shotcut.md)

### OpenShorts: picks the highlights itself, cuts mid-sentence

**Yes · 3/5 · ~$0.01 · 1.5 + 22 min · 45f3010 · CLI (main.py).** faster-whisper, Gemini to pick moments, mediapipe face tracking and word-by-word subtitles. It picked 6 moments and renders them one by one; the run stopped at the first clip in range (50 s), which follows the speaker but starts and ends mid-sentence. [Full test notes](docs/tools/openshorts.md)

### Drift: MCP server in a desktop editor, auto-reframe failed

**Yes · 2/5 · $0 · 26 + 5 min · v0.9.4 · MCP (headless).** The agent did the whole edit through `drift --headless` MCP tools. `auto_reframe` framed the wall, so the crop was set by hand with `set_clip_crop`; subtitles were small and ended with a line nobody said. Ran from the Linux AppImage in Docker. [Full test notes](docs/tools/drift.md)

### Shorts (MarioRodrigues10): a short through its API and Claude Code skill, with framing flaws

**Yes · 2/5 · $0 · 29 + 6 min · 4c582ca · local API + Claude Code skill.** Its CLI makes no subtitles, so the task went through its local API and bundled Claude Code skill: readable, synced subtitles, but the fixed crop cuts the guest after a camera change and the cut starts mid-idea. [Full test notes](docs/tools/shorts.md)

### OpenShot: a CLI built for agents, no transcription

**Partly · 4/5 · $0 · 3 + 13 min · v4.3.0 · CLI for agents (JSON).** `openshot-qt --cli` has headless sessions, JSON output and a `builtin:youtube_shorts` preset; the agent trimmed, reframed and added 20 subtitle clips in one batch. Partly because it cannot transcribe: the text came from Whisper. [Full test notes](docs/tools/openshot.md)

### short-video-maker: makes shorts from text, not from your video

**Does another task · $0 · 42b6ab0 · REST API + MCP.** Builds shorts from text scenes with stock footage; no video input. Needs a Pexels key (new keys paused on 2026-12-17); archived on 2026-12-18. [Full test notes](docs/tools/short-video-maker.md)

### yt-shorts-generator: clips a YouTube channel, not a local file

**Does another task · $0 · f232b95 · HTTP API · no license.** Watches a YouTube channel and asks OpenAI for a 30-second segment of its newest upload; needs a YouTube Data API key. No changes since July 2024. [Full test notes](docs/tools/yt-shorts-generator.md)

### OpenCut: no working editor in the version tested

**No editor in version tested · $0 · e668010.** The most starred project tested (100,638 stars) is being rewritten: `/editor` shows "Coming soon". [Full test notes](docs/tools/opencut.md)

### open-cut-editor: desktop editor with no CLI or API

**GUI only · $0 · 0e9e78d.** A Tauri app whose features are all in its interface; classified from its code, the desktop app was not built (it needs Rust). [Full test notes](docs/tools/open-cut-editor.md)

### Edituno: browser editor, graphical interface only, not open source

**GUI only · $0 · v0.9.7 · PolyForm Noncommercial.** No CLI, API or headless mode, and its license is not open source. [Full test notes](docs/tools/edituno.md)

## API Costs, Hardware and Installation Requirements

- **API costs:** only OpenShorts made paid calls: 3 Gemini calls of its moment picker, $0.00515 by its own report; OSH recorded 4 Gemini calls on the account that day, $0.01 rounded. The other nine cost $0.
- **GPU:** none needed; OpenShorts was the slowest on CPU (8 minutes to transcribe, 5 to 8 to reframe each clip).
- **Docker:** Drift on macOS older than 26 (Linux AppImage in a linux/amd64 container).
- **Keys and accounts:** OpenShorts needs `GEMINI_API_KEY`. short-video-maker needs a Pexels key; yt-shorts-generator a YouTube Data API key.

## Limitations

- One input video (an English interview with two people), one run per tool, one date, one machine, CPU only.
- One agent (Claude Code). For Shotcut, OpenShot, Drift and Shorts the agent chose the segment from the transcript; a person might pick better.
- GUI-only editors were not tried by hand. Quality was scored from frames and subtitles, not by viewers.
- These projects change fast; results apply to the versions listed.

## Updates

- **2026-12-17:** all ten tools tested.
- **2026-12-18:** short-video-maker was archived on GitHub.
- **2026-12-23:** before publication, a review lowered Drift and Shorts from 3/5 to 2/5, applying the rubric as fixed (2 = several visible flaws). The ranking of the winner did not change.

To suggest a tool or report a change, open an issue with the repository URL: new tools are tested with the same task and criteria, and `results/` is rebuilt with [scripts/build-results.py](scripts/build-results.py).

## License and citation

Data, text and frames: [CC BY 4.0](LICENSE). Scripts (`scripts/` and the `.py`/`.sh` files in `runs/`): [MIT](scripts/LICENSE). The frames derive from a CC BY video by Sandy Viteri ([attribution](assets/ATTRIBUTION.md)).

Cite as: The Open Source Hub, "Best Open Source Short-Form Video Editors: 10 GitHub Projects Tested", 2026-12-17, https://github.com/theopensourcehub/open-source-shorts-video-editors-benchmark ([CITATION.cff](CITATION.cff)).

Full analysis and other benchmarks: [theopensourcehub.com](https://theopensourcehub.com/blog/best-open-source-shorts-video-editors)
