# Demo Script (Final) — Innodata Hackathon Track 1 (Coding Task Factory)

**Target duration:** 6–8 minutes  
**Project:** `C:\Users\dell\veriminds-click-coding-task-factory`  
**Repository:** `pallets/click`  
**Base commit (all task packages):** `08b803cf32ceb2ae6a772c62d5da42757a897d44`

## Rules followed in this demo
- Show actual working project artifacts and real command outputs.
- Do not invent a task-generation pipeline.
- Do not present local simulation as Docker/Harbor runtime validation.
- Do not fabricate results.

## 1) Problem statement and project overview (45–60s)
**Say:** "Innodata Track 1 (Coding Task Factory) requires reproducible coding-task packages with clear instructions, environment, tests, and solution, validated by NOP/ORACLE behavior. Our project packages Click feature tasks into independent Harbor-style task packages."  
**Show:** `README.md` and top-level folder.

## 2) Selected repository and exact base commit (20–30s)
**Say:** "We selected `pallets/click` and pinned every task package to the same base commit: `08b803cf32ceb2ae6a772c62d5da42757a897d44`."  
**Show:** `BASE_COMMIT_INFO.md` and one `task.toml`.

## 3) Actual task-generation pipeline architecture (45–60s)
**Say (honest):** "There is no automated task-generation pipeline implemented in this repository. The actual workflow was manual/agent-assisted packaging."  
**Show actual workflow (as built):**
1. Select feature/issue and inspect Click source at the pinned base commit.
2. Implement/fix in isolated worktree and produce `solution/reference.patch`.
3. Write `instruction.md`, `task.toml`, `environment/Dockerfile`, tests, and `fail_to_pass.json` / `pass_to_pass.json`.
4. Run local verifier NOP (no patch) and ORACLE (patch applied) and save logs.
5. Assemble final task package and validation docs.

**Missing functionality (explicit):** no automated issue-to-task generator CLI/service; no automated Docker/Harbor runtime runner in this repo.

## 4) Live generation of a coding task package (30–45s)
**Say:** "Live automatic generation is not available because no pipeline is implemented. We show an actual packaged task instead."  
**Show:** `feature_01_structured_json_error_protocol/` (instruction, task.toml, Dockerfile, tests, solution, evidence).

## 5) Demonstrate all four existing features (90–120s)
Focus on the 4 requested features:
- **F1** `feature_01_structured_json_error_protocol` — opt-in JSON Click error protocol.
- **F2** `feature_02_force_color_no_color` — FORCE_COLOR/NO_COLOR env precedence.
- **F3** `feature_03_nushell_completion` — Nushell completion support.
- **F4** `feature_04_reject_repeated_options` — `reject_repeated=True` option behavior.

For each: show the `instruction.md` goal and the `solution/reference.patch` scope.  
**Note:** `feature_05_async_command_support` exists in the workspace as an independent package, but the demo focus is the 4 requested features.

## 6) Independent task-package structure (30–45s)
**Show:** each feature has its own `task.toml`, `environment/`, `tests/`, `solution/`, and evidence.  
**Say:** "Packages are independent, same base commit, no cross-feature patch dependency."

## 7) Actual NOP and ORACLE test execution (90–120s)
**Say:** "This is local NOP/ORACLE verifier execution using the packaged `run_tests.py` in an isolated temp worktree. This is **not** Docker/Harbor runtime validation."  
**Run:** F3 commands from `DEMO_TERMINAL_COMMANDS.md`.  
**Real output (captured):**
- NOP: `REWARD=0.0` / `fail_to_pass: pytest exited 1; pass_to_pass: all listed tests passed`
- ORACLE: `REWARD=1.0` / `fail_to_pass: all tests passed; pass_to_pass: all listed tests passed`

## 8) Validation logs and results (45–60s)
**Show:** `VALIDATION_STATUS.md`, `final_validation/VALIDATION_REPORT.md`, `final_validation/NOP_ORACLE_RESULTS.md`, and one feature `evidence/validation_logs/*/reward.json`.

## 9) Harbor/Docker execution (20–30s)
**Say:** "Docker/Harbor runtime was not executed on this machine because `docker` and `harbor` are not installed. No Harbor/Docker pass is claimed."  
**Show:** command check result (`docker`/`harbor` not recognized) and status docs.

## 10) Final project walkthrough (20–30s)
**Say:** "The project delivers independent Harbor-style task packages with real local NOP/ORACLE verifier evidence for the 4 requested features. The remaining step is official Docker/Harbor runtime validation on a Docker-capable machine before portal submission."