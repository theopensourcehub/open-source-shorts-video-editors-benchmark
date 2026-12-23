# How were the open source shorts video editors tested?

Methodology of the [shorts video editor benchmark](../README.md). The task, the variables and the quality rubric were fixed on 2026-12-17, **before** any tool was run. All runs happened the same day.

## The task

> From the source video, produce a **vertical 9:16** video of **30 to 60 seconds**, **with subtitles**, ready to upload to YouTube Shorts. **The tool has to do the edit.**

- The agent (Claude Code) got only the repo URL, the video and the task sentence.
- ffmpeg could be used to check the result (duration, size) or to prepare input if a tool asked for it, never to do the edit.
- If a tool does a different task (for example, it makes shorts from text instead of editing a given video), it was still tried with the video. If it could not take it, the result is **Does another task**: a finding about the tool, not a test failure.
- If the only way to do the task is a GUI (a desktop or web editor with no CLI, API or MCP), the tool counts as **not suitable for agents**: the agent checked that it installs and starts, recorded **GUI only**, and did not do the edit by hand.

## The input video

- *High Performing Organization | Successful Entrepreneur Interview*, by Sandy Viteri (YouTube), published 2019-02-13: https://www.youtube.com/watch?v=2UxCiWEK5VY
- License: Creative Commons Attribution (CC BY), as marked on YouTube. Attribution on every frame we publish: see [assets/ATTRIBUTION.md](../assets/ATTRIBUTION.md).
- 9:40, 1920x1080, horizontal, English. Two people (interviewer and interviewee) and several camera changes, which makes framing harder than a single talking head.

## The 6 variables

### 1. Result

| Value | Meaning |
|---|---|
| **Yes** | A 9:16 video of 30 to 60 s with subtitles, made from the source video by the tool |
| **Partly** | A video comes out but something is missing: not vertical, no subtitles or the wrong length. OpenShot is Partly because its CLI cannot transcribe, so the subtitle text came from another tool (decided on review, 2026-12-17) |
| **No** | It installs but does not produce the video |
| **Does another task** | What the tool does is not editing a given video |
| **No editor in version tested** (or empty) | There is no code that does what the README says (visible before running) |
| **GUI only** | The task can only be done through a graphical interface |
| Other values in the rubric, unused here | Does not install, Does not exist (404), Not run for security reasons |

When a tool fails, the cause is recorded: install, provider not covered, OSH error, repo error, limit exceeded, or GUI only.

### 2. Quality (1 to 5)

Scored only for Yes or Partly, from 3 frames (start, middle, end) extracted with ffmpeg plus the subtitle file and duration. Scored by the agent that ran each tool, then checked against the frames in a second review; no human rater, one scorer per tool. The frames are in [assets/scoring/](../assets/scoring/), extracted with [scripts/score-frames.sh](../scripts/score-frames.sh). Several runs overlapped on the same machine, so install and run minutes are indicative.

| Score | What you see |
|---|---|
| 5 | Publishable as is: good framing of the person, synced and readable subtitles, a cut that starts and ends on an idea |
| 4 | Publishable after a minor touch-up |
| 3 | Usable, but with one visible flaw: framing that loses the person, subtitles out of sync, or a cut mid-sentence |
| 2 | Several visible flaws; most would need redoing |
| 1 | Technically 9:16, but unusable |

### 3. Install and run time

In minutes, separately: **install** (from the URL to a working tool) and **run** (from launching the task to the final video). Start and end of each phase were logged with `date`.

### 4. Cost per run

In US dollars, per provider, from OSH's usage records (`osh run`, `osh usage`). Local-only tools cost $0.

### 5. Dependencies and APIs

Which paid providers the tool uses (detected with `osh scan` and confirmed at run time), whether OSH covers them, which accounts it needs, and what else must be installed (ffmpeg, GPU, Docker...).

### 6. Agent usability

| Value | Meaning |
|---|---|
| **Autonomous** | The agent did it alone, end to end |
| **Needs help** | It needed human help or decisions the tool should make (a login, a key, a choice), counted and explained |
| **Not suitable** | An agent cannot drive it (for example, an editor used only with the mouse) |

The README table also lists the **agent interface** each tool offers: CLI, API, MCP or GUI only.

## Limits per tool

- **45 minutes** per tool for install plus run.
- **$0.10** of paid API spend per tool, enforced with OSH's per-app budget, which rejects a call before sending it if it does not fit.
- Exceeding either counts as "limit exceeded". No tool hit either limit.
- At most one full paid run plus one retry.

## Machine

Mac M1 Pro, macOS 14.6, no dedicated GPU. Shotcut's bundled whisper-cli used the Mac's integrated GPU through Metal (its log shows `ggml_metal`); the other tools ran their models on CPU. Tools ran natively, under Rosetta (OpenShot's x86_64 release) or in a linux/amd64 Docker container (Drift).

## Security review

These are repos from strangers; some had 0 stars and were days old. Before installing anything, the agent reviewed the code: install scripts (`postinstall`, `setup.py`, `install.sh`), obfuscated or base64 code, binary downloads from odd domains, reads of keys, the Keychain or `~/.ssh`, and traffic to unrelated servers. Rules: no `sudo`, nothing installed system-wide, no Homebrew, no provider keys, no release binaries from repos with fewer than 100 stars, each repo in a fresh folder. Each `result.json` has a `security_review` field. No tool was refused for security reasons; findings such as committed third-party binaries are listed per tool.

## How paid APIs were paid for

Paid calls went through OSH (Open Source Hub, our gateway for paid AI APIs), so no tool saw a real provider key. Only one tool made paid calls: OpenShorts, 3 Gemini calls per the run notes; OSH recorded 4 Gemini calls that day, $0.01 rounded in OSH usage. See the disclosure in the [README](../README.md#disclosure).

## What the agent was told

The full instructions are summarised in [reproduce.md](reproduce.md#2-instructions-the-agent-got).

[Back to the benchmark](../README.md)
