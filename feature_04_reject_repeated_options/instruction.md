# Task: Add `reject_repeated=True` option to prevent repeated option usage

## Problem
Click options can be specified multiple times by default (last value wins, or values accumulate depending on configuration). There is no built-in way to reject a repeated option usage and return a clear usage error.

## Goal
Add an opt-in `reject_repeated=True` parameter for options that causes Click to raise a usage error when the option is provided more than once.

## Requirements
- Add `reject_repeated` parameter to `Option` (default `False`).
- Expose/store it on the option and include it in option info dict (`to_info_dict()`).
- When `reject_repeated=True` and the option is given more than once on the command line (including aliases), raise a `UsageError`/`BadOptionUsage` with a clear message indicating the option may only be used once.
- Support regular options and flags.
- Do not allow invalid combinations:
  - `reject_repeated=True` with `multiple=True` -> `TypeError`
  - `reject_repeated=True` with `count=True` -> `TypeError`
- Default behavior must remain unchanged (repeated options allowed by default as before).
- Keep existing option behavior and existing tests compatible.

## Acceptance criteria
- Repeated option with `reject_repeated=True` returns exit code 2 and an error mentioning "may only be used once".
- Repeated aliases are also rejected.
- Repeated flag is rejected.
- Repeated option is still allowed by default when `reject_repeated` is not set.
- Invalid combinations raise `TypeError`.
- Existing option behavior/tests remain passing.
