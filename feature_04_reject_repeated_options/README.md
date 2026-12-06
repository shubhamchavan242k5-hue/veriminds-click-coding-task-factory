# Feature 2 — Reject Repeated Options

Independent Harbor-style task package for Click `reject_repeated=True` option support.

- Base commit: `08b803cf32ceb2ae6a772c62d5da42757a897d44`
- Reference patch: `solution/reference.patch` (`src/click/core.py`, `src/click/parser.py`, `tests/test_info_dict.py`)
- Feature tests: `tests/test_reject_repeated_options.py` (fail_to_pass)
- Regression tests: selected existing option/info_dict tests (pass_to_pass)

Note: `tests/test_info_dict.py` is included in the reference patch because `Option.to_info_dict()` now includes `reject_repeated`; existing info_dict expectations must match the new field.

Status: package prepared; local Docker/Harbor runtime NOT verified in this environment.
