# Demo Screenshot Checklist

Capture only real screens. Do not fabricate or edit results.

## Required screenshots

1. **Project overview / problem framing**
   - Folder `C:\Users\dell\veriminds-click-coding-task-factory` open.
   - `README.md` visible showing Track 1 / Click / base commit.

2. **Exact base commit**
   - `BASE_COMMIT_INFO.md` showing `08b803cf32ceb2ae6a772c62d5da42757a897d44`.
   - A `task.toml` showing the same base commit.

3. **Actual workflow (no fake pipeline)**
   - `ARCHITECTURE.md` visible.
   - Optional slide/note in recording: “No automated issue-to-task pipeline implemented; manual/agent-assisted packaging”.

4. **Task package structure (real package)**
   - `feature_01_structured_json_error_protocol/` expanded showing `instruction.md`, `task.toml`, `environment/Dockerfile`, `tests/`, `solution/`, `evidence/`.

5. **All four requested features**
   - Folder view showing F1–F4.
   - One screenshot each (or one combined view) of F1–F4 `instruction.md` headers/goals.
   - Patch scope lines (`diff --git` / file paths) for F1–F4.

6. **Independent package structure**
   - Side-by-side or sequential view showing each feature has its own `task.toml`, `tests/`, `solution/`.

7. **Actual NOP execution (local verifier, not Docker/Harbor)**
   - Terminal showing the NOP command run.
   - Visible output containing `REWARD=0.0` and reason.

8. **Actual ORACLE execution (local verifier, not Docker/Harbor)**
   - Terminal showing ORACLE command run after patch apply.
   - Visible output containing `REWARD=1.0` and reason.

9. **Validation logs/results**
   - `VALIDATION_STATUS.md`.
   - `final_validation/NOP_ORACLE_RESULTS.md`.
   - A feature `evidence/validation_logs/nop/reward.json` and `oracle/reward.json`.

10. **Docker/Harbor status (honest)**
    - Terminal showing `docker --version` / `harbor --version` not recognized (this machine), OR actual Harbor runtime logs if run on a Docker-capable machine.
    - `FINAL_PROJECT_STATUS.md` showing Docker/Harbor NOT RUN.

11. **Final walkthrough / remaining gaps**
    - `SUBMISSION_CHECKLIST.md` or `final_validation/REMAINING_ISSUES.md` showing remaining blocker: Docker/Harbor runtime.

## Labeling notes (must be visible or spoken)
- “Local verifier simulation / local execution” when showing local NOP/ORACLE.
- “Docker/Harbor runtime NOT RUN” unless real Harbor logs are captured.
- “No automated pipeline implemented” (do not imply a generator exists).