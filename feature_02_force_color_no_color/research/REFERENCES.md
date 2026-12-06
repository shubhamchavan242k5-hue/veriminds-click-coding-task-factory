# References

## Local repository sources

All local line references are to Click commit `08b803cf32ceb2ae6a772c62d5da42757a897d44`.

- [`src/click/utils.py`](../../../click/src/click/utils.py), `echo()` (236-328).
- [`src/click/globals.py`](../../../click/src/click/globals.py), `resolve_color_default()` (54-67).
- [`src/click/_compat.py`](../../../click/src/click/_compat.py), `should_strip_ansi()` (502-513) and `isatty()` (540-544).
- [`src/click/core.py`](../../../click/src/click/core.py), `Context` color argument and inheritance (368-385, 521-525).
- [`src/click/termui.py`](../../../click/src/click/termui.py), `style()`, `unstyle()`, and `secho()` (641-811).
- [`docs/utils.md`](../../../click/docs/utils.md) (50-84); [`docs/testing.md`](../../../click/docs/testing.md) (123-153).
- [`tests/test_utils/test_echo.py`](../../../click/tests/test_utils/test_echo.py) (61-88); [`tests/test_compat.py`](../../../click/tests/test_compat.py) (88-120); [`tests/test_testing.py`](../../../click/tests/test_testing.py) (474-505).

## Standards and upstream discussion

- [NO_COLOR convention](https://no-color.org/) — non-empty `NO_COLOR` disables default ANSI styling; empty means unset; user configuration and per-instance command-line arguments can override it.
- [FORCE_COLOR convention](https://force-color.org/) — non-empty values, regardless of contents, force ANSI styling; its example implementation provides the force-wins collision behavior noted in the precedence analysis.
- [Click issue #3022: Support `FORCE_COLOR` and `NO_COLOR`](https://github.com/pallets/click/issues/3022) — feature request for `echo()` / `secho()` defaults; API state checked 2026-12-06 was open.
- [Click issue #3022 API record](https://api.github.com/repos/pallets/click/issues/3022) and [comment describing Click Extra](https://github.com/pallets/click/issues/3022#issuecomment-3148251647).
- [Click PR #3568](https://github.com/pallets/click/pull/3568) and its [diff](https://github.com/pallets/click/pull/3568.diff) — directly proposes #3022 behavior via `resolve_color_default()`; closed without merge and labeled `rejected AI` when checked.
- [Click PR #3845](https://github.com/pallets/click/pull/3845) and its [diff](https://github.com/pallets/click/pull/3845.diff) — proposes `NO_COLOR`, `FORCE_COLOR`, and `PYTHON_COLORS`; closed without merge and labeled `rejected AI` when checked. Its false-value policy differs from the FORCE_COLOR standard.
- [Earlier Click issue #558](https://github.com/pallets/click/issues/558), `FORCE_COLOR` in `echo()`; [issue #1090](https://github.com/pallets/click/issues/1090), color output from CI jobs; [issue #2781](https://github.com/pallets/click/issues/2781), preserving `secho()` output in a pipeline.

## Third-party overlap

- [Click Extra color documentation](https://kdeldycke.github.io/click-extra/colorize.html) documents color CLI options and environment handling.
- [Click Extra implementation reference](https://github.com/kdeldycke/click-extra/blob/main/click_extra/colorize.py#L170-L193), linked from the comment on issue #3022. Its current documentation describes different false-value semantics from the strict FORCE_COLOR convention; see [its color policy documentation](https://github.com/kdeldycke/click-extra/blob/main/docs/colorize.md).

External pages are living resources. Their state and semantics were inspected for this research snapshot dated 2026-12-06; links should be rechecked before implementation or publication.