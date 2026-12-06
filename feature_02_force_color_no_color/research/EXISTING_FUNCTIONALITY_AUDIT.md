# Existing Functionality Audit

## Checkout audited

The local repository is `C:\Users\dell\click`, branch `main`, at base commit `08b803cf32ceb2ae6a772c62d5da42757a897d44` (`Python 3.11 cleanups (#3921)`, dated 2026-11-16). The checkout was clean before documentation preparation. Line numbers below are from this commit.

## Current Click behavior

- `src/click/utils.py:236-328`, `echo()`: accepts `color: bool | None`. It calls `resolve_color_default(color)` and passes the result to `should_strip_ansi`. `color=True` keeps ANSI sequences; `color=False` strips them; `None` delegates to context/default stream detection.
- `src/click/globals.py:54-67`, `resolve_color_default()`: returns a non-`None` color argument unchanged; otherwise it returns the active context's `color`, or `None` if there is no active context. It does not read either environment variable.
- `src/click/_compat.py:502-513`, `should_strip_ansi()`: an explicit boolean decides stripping directly. With no explicit boolean it uses `isatty()` and allows Jupyter kernel output as a special case. `isatty()` is defined at lines 540-544.
- `src/click/core.py:368-385` and `521-525`, `Context`: `color` defaults to `None`, and a child context inherits its parent's color when the child does not supply one.
- `src/click/termui.py:641-777`, `style()` and `unstyle()`: `style()` constructs ANSI sequences without consulting the destination or environment; `unstyle()` unconditionally strips ANSI sequences.
- `src/click/termui.py:780-811`, `secho()`: styles non-byte messages and calls `echo()` with the same `color` argument. Its output therefore follows `echo()` behavior.
- Other color-aware output paths include prompt/confirmation handling (`src/click/termui.py:95-100`), pagers and progress bars (`src/click/termui.py:360-364`, `579-599`), and exception display (`src/click/exceptions.py:46-50`). They use the color resolver or explicit stream handling and should be considered when defining consistency.

## Existing tests and documentation

- `tests/test_utils/test_echo.py:61-88` verifies `echo(color=True/False)` and TTY-dependent behavior.
- `tests/test_compat.py:88-120` verifies explicit color and automatic `should_strip_ansi()` behavior.
- `tests/test_testing.py:474-505` covers `CliRunner` color and context settings. `docs/testing.md:123-153` explains how `context_settings={"color": True}` differs from `CliRunner.invoke(color=True)`.
- `docs/utils.md:50-84` documents ANSI stripping, `style()`, and `secho()` but does not document these environment variables.
- Searches of the source, tests, documentation, and `CHANGES.md` at the audited commit found no `FORCE_COLOR` or `NO_COLOR` support. Existing color options are explicit `color` arguments/context settings, not a built-in `--color` option on every Click command.

## Audit conclusion

Click already supports explicit on/off color decisions and automatic stream detection. It does not apply `FORCE_COLOR` or `NO_COLOR` as defaults. `style()` and `unstyle()` are transformations rather than output-policy entry points, so they do not themselves gain environment-dependent behavior; the decision point is writing or another color-aware output path.