# Task: Honor FORCE_COLOR and NO_COLOR for Click color defaults

## Problem
Click currently decides whether to emit ANSI color codes based on an explicit `color` argument, the active `Context.color`, or terminal auto-detection. It does not consult the common `NO_COLOR` and `FORCE_COLOR` environment variables. This makes it hard for users to disable color in CI/log files (NO_COLOR) or force color in environments where auto-detection is conservative (FORCE_COLOR), without changing code.

## Goal
Add environment-variable-aware default color resolution so Click commands respect `NO_COLOR` and `FORCE_COLOR` when no explicit color choice is provided.

## Public API / behavior contract
- Keep existing public APIs unchanged (`click.echo`, `click.secho`, `click.style`, `click.termui`, `Context.color`, `CliRunner`).
- The explicit `color` argument to Click APIs (e.g. `echo(..., color=True/False)`, `secho(..., color=True/False)`) must continue to win over environment variables and context.
- The active `Context.color` value, when explicitly set (not `None`), must continue to win over environment variables.
- When neither an explicit `color` argument nor a non-`None` `Context.color` is present, resolve color default using environment variables:
  - `NO_COLOR`: if present and not an empty string (regardless of value), disable ANSI color by default.
  - `FORCE_COLOR`: if present, force color by default unless its value is `"0"`. A value of `"0"` disables forced color. An empty string or any other value forces color.
- Precedence (highest to lowest): explicit `color` argument > `Context.color` (non-None) > `NO_COLOR` (present, non-empty) > `FORCE_COLOR` (present) > existing auto-detection.
- Default behavior must remain unchanged when neither `NO_COLOR` nor `FORCE_COLOR` is set.

## Scope / constraints
- Implement the minimum change needed in Click's color-default resolution.
- Do not add new dependencies.
- Do not break existing terminal auto-detection behavior.
- Do not remove or weaken existing APIs.

## Acceptance criteria
- `FORCE_COLOR=1` (or any non-`0` value, including empty string) causes colorized output when color is otherwise auto-detected off (e.g. non-TTY capture) and no explicit color/context color is set.
- `FORCE_COLOR=0` does not force color.
- `NO_COLOR=1` (or any non-empty value) disables color by default.
- `NO_COLOR` set to empty string does not disable color.
- When both are set, `NO_COLOR` (non-empty) takes precedence over `FORCE_COLOR`.
- Explicit `color=True`/`color=False` overrides env vars.
- Existing behavior with no env vars is unchanged.
- Relevant existing Click tests still pass.
