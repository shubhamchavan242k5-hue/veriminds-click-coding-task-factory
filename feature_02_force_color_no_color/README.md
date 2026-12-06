# F03 — FORCE_COLOR / NO_COLOR Support (Click)

This folder contains a **Harbor-style coding-task package** plus the original research/planning docs for the FORCE_COLOR / NO_COLOR feature on `pallets/click` base commit `08b803cf32ceb2ae6a772c62d5da42757a897d44`.

## Status (honest)
- **Task package:** prepared (instruction, task.toml, Dockerfile, tests, fail_to_pass/pass_to_pass, reference patch, solve.sh).
- **Local verifier simulation (same logic as tests/run_tests.py):** PASS (NOP reward 0.0, ORACLE reward 1.0).
- **Docker/Harbor runtime:** NOT RUN / BLOCKED on this machine (Docker not installed).

## Feature summary
- Opt-in behavior via environment variables when no explicit color/context color is set.
- `NO_COLOR` non-empty disables color by default.
- `FORCE_COLOR` present forces color (`FORCE_COLOR=0` disables forcing).
- Precedence: explicit `color` arg > `Context.color` (non-None) > `NO_COLOR` (non-empty) > `FORCE_COLOR` (present) > auto-detection.
- Default behavior unchanged when env vars are unset.

## Package layout
- `instruction.md`
- `task.toml`
- `environment/Dockerfile`
- `solution/reference.patch`, `solution/solution.patch`, `solution/solve.sh`
- `tests/test_force_color_no_color.py`, `tests/fail_to_pass.json`, `tests/pass_to_pass.json`, `tests/test.sh`, `tests/run_tests.py`
- `evidence/` (local simulation logs)
- `research/`, `planning/`, `status/` (original research docs)

## Local simulation evidence
- NOP: reward `0.0` (4 fail_to_pass failed, 9 pass_to_pass passed)
- ORACLE: reward `1.0` (all listed tests passed)
See `evidence/validation_logs/`.
