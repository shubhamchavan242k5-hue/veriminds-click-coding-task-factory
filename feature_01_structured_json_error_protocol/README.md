# Click F01 – Structured JSON Error Protocol

This package contains a Harbor coding task for **pallets/click** (base commit `08b803cf32ceb2ae6a772c62d5da42757a897d44`).

## Feature

Add an opt-in `error_format="json"` mode so Click-managed errors are emitted as one structured JSON object on stderr (standalone mode), while preserving default text behavior.

## Package contents

- `instruction.md` – task instructions for the agent
- `task.toml` – Harbor task configuration
- `environment/Dockerfile` – reproducible environment (pinned Click checkout)
- `solution/solve.sh` – oracle entrypoint
- `solution/reference.patch` – reference implementation patch (also `solution.patch`)
- `tests/test.sh` – verifier entrypoint
- `tests/run_tests.py` – reward/verifier runner
- `tests/test_json_error_protocol.py` – feature/compatibility tests
- `tests/fail_to_pass.json` – feature tests expected to fail on NOP
- `tests/pass_to_pass.json` – regression/compatibility tests expected to pass

## Expected validation

- **NOP (no solution):** fail-to-pass tests fail, pass-to-pass tests pass → reward `0.0`
- **ORACLE (apply reference patch):** all tests pass → reward `1.0`

## Notes

- The reference patch changes only `src/click/core.py` and `src/click/exceptions.py`.
- JSON mode is opt-in; default Click text error behavior is preserved.
- This package follows the Harbor task layout used by the VeriMinds task factory (`schema_version = "1.4"`).
