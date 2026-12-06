# Demo Recording Guide (Final)

## Objective
Record a clear 6–8 minute demo that shows the actual working project and honest validation status for Innodata Hackathon Track 1 (Coding Task Factory).

## Before recording
- Close unrelated windows/notifications.
- Open folder: `C:\Users\dell\veriminds-click-coding-task-factory`.
- Open a PowerShell terminal in that folder.
- Open these files in editor tabs: `README.md`, `BASE_COMMIT_INFO.md`, `ARCHITECTURE.md`, `VALIDATION_STATUS.md`, `FINAL_PROJECT_STATUS.md`.
- Have `demo/DEMO_TERMINAL_COMMANDS.md` ready.
- If you plan to run live local NOP/ORACLE, confirm `python` and local clone `C:\Users\dell\click` exist.

## Recording setup
- Resolution: 1920x1080 recommended.
- Record full screen or a clean window region.
- Font size large enough to read terminal output.
- Use a quiet environment; speak slowly and clearly.

## What to show (in order)
1. **Problem statement + project overview** (README/folder).
2. **Repo + exact base commit** (`pallets/click`, `08b803cf32ceb2ae6a772c62d5da42757a897d44`).
3. **Actual architecture/workflow** — state clearly there is **no automated task-generation pipeline** implemented.
4. **Live generation substitute** — show a real packaged task folder (do not fake generation).
5. **All four requested features** (F1–F4): instruction + patch scope.
6. **Independent package structure** (per-feature task.toml/tests/solution).
7. **Actual NOP/ORACLE execution** (local verifier simulation; label as NOT Docker/Harbor runtime).
8. **Validation logs/results** (reward files and status docs).
9. **Harbor/Docker status** — only claim if genuinely run; otherwise show not installed/not run.
10. **Final walkthrough** — what is complete, what is missing.

## What to say clearly (honesty lines)
- "This is local verifier execution using the packaged verifier, not Docker/Harbor runtime validation."
- "Docker/Harbor runtime was not run on this machine because Docker/Harbor is not installed."
- "No automated task-generation pipeline is implemented in this repository."

## Do not do
- Do not claim Docker/Harbor runtime validation unless you actually ran it.
- Do not fabricate outputs, screenshots, or logs.
- Do not hide missing functionality (no automated pipeline).
- Do not upload/publish the video as part of this preparation.

## Suggested timing (6–8 min)
- 0:00–0:45 Problem/overview
- 0:45–1:10 Repo/base commit
- 1:10–1:55 Actual workflow/architecture (no pipeline)
- 1:55–2:25 Real task package structure
- 2:25–3:45 Four features (F1–F4)
- 3:45–4:30 Independent structure
- 4:30–6:00 Live local NOP/ORACLE execution
- 6:00–6:45 Logs/results + Docker/Harbor status
- 6:45–7:30 Final walkthrough / next steps

## After recording
- Save the video locally (do not upload).
- Keep the terminal output visible in the recording.
- If Docker/Harbor runtime is later run on a capable machine, record a short addendum with real runtime logs.