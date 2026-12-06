# Task: Add Nushell shell completion support

## Problem
Click supports shell completion generation for Bash, Zsh, Fish, and PowerShell, but not for Nushell. Nushell has a different external completer protocol (JSON-based) and requires a source script that integrates with Nushell's external completer configuration.

## Goal
Add Nushell completion support to Click's shell completion system.

## Requirements
- Register a Nushell completion implementation that can be selected by name (`nushell`) and source generation (`nushell_source`).
- Provide a Nushell source template/script that:
  - preserves an existing external completer (delegates when command is not the target command),
  - invokes the Click command with `COMP_WORDS` JSON and the completion env var set to `nushell_complete`,
  - returns Nushell-shaped JSON completions.
- Implement Nushell completion argument parsing from `COMP_WORDS` JSON (list of strings). The completion should use command args excluding the executable and the token being completed; incomplete token is the last item (or empty).
- Format completion items as JSON objects with `value` and optional `description` (help) fields.
- `complete()` should return a JSON array of completion objects.
- Keep existing Bash/Zsh/Fish/PowerShell behavior unchanged.

## Acceptance criteria
- `click.shell_completion.get_completion_class("nushell")` returns the Nushell completion class.
- Nushell source generation works and includes preservation/delegation of existing completer.
- Completion args parsing handles empty token, subcommands, and multi-word token cases.
- Completion formatting includes `description` only when help is present.
- Completion output is a JSON array.
- Existing shell completion tests continue to pass.
