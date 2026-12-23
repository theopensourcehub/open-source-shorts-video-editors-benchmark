# Run notes: OpenCut-app/OpenCut (2026-12-17)

Tool: OpenCut, commit e668010. Start 20:38, end 20:41 (CET). Driven by Claude Code.

Result: **No editor in version tested**: there is no code that edits video in this repo today.

## What is in the repo

- The main repo is a **rewrite from scratch** (README, Status section: "OpenCut is being rewritten from the ground up"). 130 tracked files; 98 in `apps/`, most of them shadcn/ui components.
- The editor code is **not in a submodule** (no `.gitmodules`): it is in the **archived** repo `opencut-app/opencut-classic` (308 stars, archived). The new README calls it "the one to reach for today".
- `opencut.app` still serves the classic version; the rewrite will go to `new.opencut.app`.
- In the new repo: `apps/web/src/routes/editor.tsx` is literally `<h1>Editor</h1><p>Coming soon.</p>`; `apps/api/src/index.ts` only has `/`, `/health` and `/echo`; `apps/desktop` (Rust/GPUI) is 427 lines of interface (empty panels and theme).
- Announced for the future in the README: editor API, plugins, an MCP server for agents, headless mode / batch render, a scripting tab. **None of it exists yet.**
- There are many branches (canvas-rendering, desktop, codebase-overhaul...); they were not reviewed in depth, since the README points to classic.

## Classic (reviewed only, not run; archived and not the assigned repo)

Next.js app. Export happens in the browser (`services/renderer/scene-exporter.ts`, `media/mediabunny.ts`). Its API routes are only auth, feedback, health and sound search. **No CLI, export API or headless mode.** An agent could only use it by clicking in the interface, so it would also be "not suitable" for agents.

## Start (web)

- `bun install` in `apps/web` (the moon/proto scripts from the README were not used: proto and moon are not installed): 618 packages in 31 s.
- `bun run dev` (vite, port 5173): `curl /` -> 200; `/editor` returns the HTML with "Coming soon". Stopped afterwards.

## Result

The task was not attempted. Cost $0, no paid calls. `osh scan` ([scan.txt](scan.txt)): no provider detected; it only flags api.marblecms.com in classic's `.env.example`, which is a blog CMS.

## Security

No `postinstall`, `preinstall` or `prepare` in the package.json files. No base64 or obfuscation. The moon task `upload-logos` only uploads brand SVGs to R2 and is run by hand. Nothing suspicious found.
