# Validation Status

| Feature | Patch applies (base) | Local NOP sim | Local ORACLE sim | Docker/Harbor runtime |
|---|---|---:|---:|---|
| F1 Structured JSON Error Protocol | PASS | 0.0 | 1.0 | NOT RUN |
| F2 FORCE_COLOR / NO_COLOR | PASS | 0.0 | 1.0 | NOT RUN |
| F3 Nushell Completion | PASS | 0.0 | 1.0 | NOT RUN |
| F4 Reject Repeated Options | PASS | 0.0 | 1.0 | NOT RUN |
| F5 Async Command Support (workspace package) | PASS | 0 | 1 | NOT RUN |

Notes:
- Local simulations were executed on this machine (isolated temp worktree, base commit `08b803cf32ceb2ae6a772c62d5da42757a897d44`).
- Docker/Harbor runtime was NOT executed because Docker/Harbor are not installed.
