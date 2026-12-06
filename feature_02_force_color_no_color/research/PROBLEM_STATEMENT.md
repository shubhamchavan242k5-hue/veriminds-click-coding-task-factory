# Problem Statement

Click's current automatic color handling follows whether the destination stream looks like an interactive terminal. This is a useful default for ordinary terminals and plain files, but terminal detection alone cannot express what the user or a wrapper process wants.

## User and developer problems

- CI systems commonly capture stdout and stderr through pipes or files. Some web log viewers render ANSI sequences, but automatic non-TTY detection can cause Click to remove those sequences before the viewer receives them.
- A developer may pipe output through a pager or log collector that can preserve ANSI styling, yet the Click process sees only a non-TTY stream.
- Users who prefer plain text have to rely on per-command flags or application-specific settings. A shell-wide opt-out gives a more consistent preference across compatible tools.
- CLI tests and golden-output fixtures can become environment-sensitive if color defaults are implicit. Tests need to set color-related environment variables deliberately and assert both styled and plain output.
- A single environment setting needs predictable semantics across Click APIs, output streams, nested commands, and platforms.

## Scope

The requested feature is a default-selection policy for Click's existing ANSI handling, particularly `echo()` and `secho()`. It is not a terminal capability detector, a new color palette, a replacement for `style()`/`unstyle()`, or a guarantee that every downstream log viewer renders ANSI codes. This work is research and planning only; no source behavior is changed here.