# NOP / ORACLE Results (Pre-Submission Revalidation)

Date: 2026-04-06  
Base commit: `08b803cf32ceb2ae6a772c62d5da42757a897d44`  
Method: local packaged verifier execution in isolated temp worktree (**NOT Docker/Harbor runtime**)

| Feature | Patch applies | fail_to_pass (patched) | pass_to_pass (patched) | NOP | ORACLE | Docker/Harbor |
|---|---:|---:|---:|---:|---:|---:|
| F1 Structured JSON Error Protocol | PASS | PASS (20 passed) | PASS (13 passed) | 0.0 | 1.0 | NOT RUN |
| F2 FORCE_COLOR / NO_COLOR | PASS | PASS (4 passed) | PASS (9 passed) | 0.0 | 1.0 | NOT RUN |
| F3 Nushell Completion | PASS | PASS (10 passed) | PASS (10 passed) | 0.0 | 1.0 | NOT RUN |
| F4 Reject Repeated Options | PASS | PASS (5 passed) | PASS (11 passed) | 0.0 | 1.0 | NOT RUN |

Evidence: `final_validation/pre_submission_2026-04-06/` (per-feature logs + `summary.json`).
