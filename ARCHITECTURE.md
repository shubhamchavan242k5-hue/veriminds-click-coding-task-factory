# Architecture

5 independent Harbor-style task packages, all based on the same Click base commit (`08b803cf32ceb2ae6a772c62d5da42757a897d44`).

Each package contains:
- instruction.md
- task.toml
- environment/Dockerfile
- solution/reference.patch + solution/solve.sh
- tests/ (test.sh, run_tests.py, feature tests, fail_to_pass.json, pass_to_pass.json)
- evidence/validation_logs/

No feature patch depends on another.

Feature 5 adds a stdlib `asyncio` callback bridge at `Context.invoke`; it preserves existing synchronous callback results and does not depend on the other feature patches. Its exact source diff and compatibility limits are documented in `feature_05_async_command_support/docs/IMPLEMENTATION_NOTES.md`.
