# Structured JSON Error Protocol for Click

## Problem

Click commands can report errors in a human-readable text format, but automation and tooling often need machine-readable error details. Add an opt-in JSON error mode so Click-managed errors can be emitted as a structured JSON object without breaking existing text behavior.

## Goal

When JSON error mode is enabled, a Click command that fails with a Click-managed error should emit exactly one JSON object to standard error and preserve the normal exit code.

When JSON error mode is not enabled, existing Click behavior must remain unchanged.

## Public API

Support an opt-in setting named `error_format` with the value `"json"`.

The setting must be accepted through Click's normal context configuration path (for example, command context settings / context construction), so it works for normal command invocation and nested commands.

The default behavior must remain the current text output.

## JSON Error Output Contract

When `error_format="json"` is active and a Click-managed error is handled in standalone mode:

- Write exactly one JSON object to `stderr`.
- Do not write the JSON error object to `stdout`.
- Preserve the existing exit code.
- The JSON object must be valid UTF-8 JSON.

The JSON object must contain these fields:

- `kind` (string): the Click error kind/class name (for example `UsageError`, `BadParameter`, `MissingParameter`, `ClickException`, `Abort`, or a custom `ClickException` subclass name).
- `message` (string): the formatted error message for the error.
- `command_path` (string or `null`): the command path for the context that raised/handled the error when available.
- `exit_code` (integer): the exit code that Click will use.

Optional fields:

- `param` (string): include when a specific parameter/option is available (for example missing/invalid parameter cases).
- `hint` (string): include a help hint when Click would normally provide one for a usage error.

Do not include tracebacks.
Do not include raw sensitive parameter values by default.

## Error Coverage

JSON mode must handle these Click-managed cases:

- `UsageError`
- `BadParameter` / invalid parameter values
- missing required parameters
- `Abort` (including keyboard-interrupt style abort handling that Click manages)
- other `ClickException` subclasses

Custom `ClickException` subclasses must keep their exit code and formatted message.

## Behavioral Requirements

1. **Backward compatibility:** default text error output is unchanged when `error_format` is not set to `"json"`.
2. **Standalone mode:** JSON formatting applies when Click handles the error in standalone mode.
3. **Non-standalone mode:** when `standalone_mode=False`, exceptions must propagate as they do today (no JSON error output should be emitted by Click as a formatted error response).
4. **Nested commands:** `command_path` must reflect the nested command path (for example `cli sub`).
5. **Output separation:** successful stdout output must not be contaminated; JSON errors go to stderr.
6. **One object:** emit exactly one JSON error object for a handled error.
7. **No traceback leakage:** JSON mode must not dump Python tracebacks for handled Click errors.
8. **Arbitrary Python exceptions:** do not convert arbitrary non-Click exceptions into Click JSON errors.

## Example

For a command configured with JSON error mode, invoking a missing required option should produce stderr similar to:

```json
{"kind":"MissingParameter","message":"Missing option '--name'.","command_path":"cmd","exit_code":2,"param":"--name","hint":"Try 'cmd --help' for help."}
```

(The exact message text may follow Click's normal formatting for the specific error.)

## Acceptance Criteria

- The `error_format="json"` option is accepted through normal Click context configuration.
- Missing option/argument and invalid value errors produce valid JSON on stderr with the required fields.
- `Abort` produces a JSON error with exit code 1.
- Nested command errors include the nested `command_path`.
- Unicode/special characters are preserved in valid JSON.
- Default text mode remains unchanged.
- Non-standalone mode still raises/propagates exceptions.
- Custom `ClickException` subclasses are rendered as JSON with their own kind/exit code/message.
- Existing Click tests continue to pass.
