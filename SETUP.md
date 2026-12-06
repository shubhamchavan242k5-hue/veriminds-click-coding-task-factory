# Setup / Reproduction

## Prerequisites
- Python 3.11+
- Git
- pytest (`pip install pytest pytest-timeout`)
- Docker + Harbor 0.25.x (for runtime validation)

## Local simulation (any feature)
1. Clean checkout/worktree at `08b803cf32ceb2ae6a772c62d5da42757a897d44`
2. Copy feature test into checkout `tests/`
3. NOP: run verifier with no patch (expect reward 0.0)
4. ORACLE: apply `solution/reference.patch`, rerun verifier (expect reward 1.0)

Feature 5 has an independent runner at `feature_05_async_command_support/tests/run_tests.py`; its exact NOP/ORACLE commands and logs are in `feature_05_async_command_support/evidence/validation_logs/validation_summary.md`.

Docker/Harbor runtime was **NOT RUN** in this environment: neither Docker nor the Harbor CLI is available. Local pytest results are not Docker/Harbor results.
