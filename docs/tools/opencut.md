# Can OpenCut make a YouTube Short? Test results (2026-12-17)

**Not today: the OpenCut repo has no video editor in it.** OpenCut is being rewritten from scratch; its `/editor` route shows "Coming soon" and its API only has `/`, `/health` and `/echo`. The working editor lives in the archived `opencut-app/opencut-classic` repo, which exports in the browser and has no CLI or API, so an agent cannot drive it either. Result: **No editor in version tested**, $0.

| | |
|---|---|
| Repo | [OpenCut-app/OpenCut](https://github.com/OpenCut-app/OpenCut) (100,638 stars on 2026-12-17) |
| Version tested | commit e668010 |
| License | MIT |
| Agent interface | None today. The README announces an editor API, an MCP server and a headless mode; none exists yet |
| Paid APIs | None |

## What is in the repo?

- README, Status section: "OpenCut is being rewritten from the ground up".
- `apps/web/src/routes/editor.tsx` is `<h1>Editor</h1><p>Coming soon.</p>`.
- `apps/api/src/index.ts`: only `/`, `/health` and `/echo`.
- `apps/desktop` (Rust/GPUI): 427 lines of interface with empty panels.
- `bun install` and `bun run dev` work: `GET /` returns 200 and `/editor` returns "Coming soon".

## What about opencut-classic?

The README calls the archived classic repo "the one to reach for today". It was reviewed but not run (it is not the assigned repo): a Next.js app that exports in the browser (mediabunny), with API routes only for auth, feedback, health and sound search. No CLI, export API or headless mode, so it is GUI only for an agent.

## Files

- [Run notes](../../runs/OpenCut-app_OpenCut/notes.md) · [result.json](../../runs/OpenCut-app_OpenCut/result.json) · [scan.txt](../../runs/OpenCut-app_OpenCut/scan.txt)

[Back to the benchmark](../../README.md)
