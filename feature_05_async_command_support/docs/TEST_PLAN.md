# Test Plan and Results

## Test Coverage

`tests/test_async_command_support.py` contains 15 deterministic tests split into:

- **10 fail-to-pass cases:** async callback execution and resolved results; propagated exceptions and Click exit codes; context and parameter access; nested async group/subcommand callbacks; mixed sync/async chains and result callbacks; nested async `Context.invoke`.
- **5 pass-to-pass cases:** ordinary synchronous callback behavior; synchronous callbacks that return awaitables remain unchanged; synchronous exception behavior; existing Click subcommand and chain regressions.

The in-tree `tests/test_async.py` adds 6 tests for callback execution/results, decorated callback context and parameters, exception propagation, exit codes, mixed chains, and async nested context invocation. Tests use `asyncio.sleep(0)` only to yield control, not as a timing assertion.

## Independent NOP / ORACLE

Both worktrees use base commit `08b803cf32ceb2ae6a772c62d5da42757a897d44`.

- **NOP:** applied no feature patch. `fail_to_pass`: 10 failed as expected; `pass_to_pass`: 5 passed; reward `0`. The failures show callbacks were not awaited, including missing output, coroutine-valued results, swallowed async exceptions/exit behavior, and a chain result type error. Logs and JUnit XML are in `evidence/validation_logs/nop_final/`.
- **ORACLE:** applied only `solution/reference.patch`. `fail_to_pass`: 10 passed; `pass_to_pass`: 5 passed; reward `1`. The in-tree async tests also passed 6/6. Logs and JUnit XML are in `evidence/validation_logs/oracle_final/`.
- The final reference and solution patches are identical and `git apply --check` succeeds against a clean base.

## Broader Validation

- Configured Click pytest run on Python 3.11.3: **2,550 passed, 108 skipped, 31,000 deselected, 1 xfailed**, exit code `0`; JUnit XML: `evidence/validation_logs/implementation_final/python311_full_suite.xml`.
- Ruff check and Ruff format check passed for `src/click/core.py` and `tests/test_async.py`.
- Ruff lint passed for the package's `run_tests.py` and test module. Package-level `ruff format --check` reports only missing EOF newlines in those two standalone generated Python files; no test behavior is affected.
- `task.toml` parsed with Python 3.11's `tomllib` using schema version `1.4`.
- The four existing feature reference patches each pass `git apply --check` against the same clean base; their existing reward files remain NOP `0.0` / ORACLE `1.0`.

## Harbor Runtime

Docker and the Harbor CLI are unavailable on this machine. Actual container build and Harbor validation were **NOT RUN**; local pytest results are not presented as Harbor results.