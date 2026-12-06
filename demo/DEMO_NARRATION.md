# Demo Narration (Final) — Innodata Hackathon Track 1

## 1. Problem statement and project overview
"Hi, this is Team VeriMinds. This demo is for Innodata AI Hackathon Track 1, the Coding Task Factory track. The goal of this track is to produce reproducible coding-task packages that include clear instructions, an environment, tests, and a solution, and that can be validated with NOP and ORACLE behavior. Our project packages Click feature tasks into independent Harbor-style task packages."

## 2. Repository and base commit
"We selected the `pallets/click` repository. All task packages in this project are pinned to the same exact base commit: `08b803cf32ceb2ae6a772c62d5da42757a897d44`. This keeps the tasks reproducible and independent."

## 3. Actual task-generation pipeline architecture
"I want to be clear and honest here: there is no automated task-generation pipeline implemented in this repository. There is no CLI or service that automatically converts an issue into a task package. The actual workflow we used was manual and agent-assisted. We inspected the feature at the pinned base commit, created an isolated patch, wrote the instruction and tests, defined fail-to-pass and pass-to-pass cases, packaged the Harbor-style files, and then ran local verifier checks. The missing piece for full factory automation is an automatic issue-to-task generator and an automated Docker or Harbor runtime runner."

## 4. Live generation of a coding task package
"Because automatic generation is not implemented, I am not going to fake a live generator. Instead, I will show an actual packaged task that we produced. This package includes the instruction, task metadata, Dockerfile, tests, solution patch, and evidence logs."

## 5. The four existing features
"Our demo focuses on the four requested features. Feature 1 is a structured JSON error protocol for Click-managed errors, with opt-in behavior that preserves the default text output. Feature 2 adds FORCE_COLOR and NO_COLOR support with clear precedence rules. Feature 3 adds Nushell completion support. Feature 4 adds `reject_repeated=True` so repeated options, aliases, or flags can be rejected with a clear usage error. Each feature has its own patch and its own tests."

## 6. Independent task-package structure
"Each feature is packaged independently. It has its own instruction, task.toml, environment Dockerfile, test scripts, fail-to-pass and pass-to-pass lists, and solution files. They all use the same base commit, but no feature depends on another feature's patch."

## 7. Actual NOP and ORACLE test execution
"Now I will show actual local NOP and ORACLE verifier execution using the packaged verifier script in an isolated temporary worktree. This is real execution, but it is not Docker or Harbor runtime validation. For the Nushell feature, NOP returns reward 0.0 because the new tests fail before the patch while the pass-to-pass checks still pass. After applying the reference patch, ORACLE returns reward 1.0 because the fail-to-pass and pass-to-pass tests both pass."

## 8. Validation logs and results
"The same local verification evidence is saved in the project. You can see the validation status summary and the per-feature reward logs and test logs. These show what was actually run and what passed."

## 9. Harbor and Docker execution
"We did not run Docker or Harbor runtime on this machine because Docker and the Harbor CLI are not installed here. So we are not claiming Harbor or Docker validation. That runtime check is still a required next step on a Docker-capable machine."

## 10. Final walkthrough
"To summarize: this project contains independent Harbor-style task packages for the four requested Click features, with real local NOP and ORACLE verifier evidence. The main gap is automated task generation and official Docker or Harbor runtime execution. With those runtime artifacts added, the package set is ready for final submission."