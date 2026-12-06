# Feature Overview

## What the variables mean

`FORCE_COLOR` is a convention for asking a command-line program to emit ANSI color even when output is redirected or the stream is not detected as a terminal. The FORCE_COLOR standard says a non-empty value enables color, regardless of the value's contents. Therefore `FORCE_COLOR=0` still means “force color” under that standard.

`NO_COLOR` is an informal convention for asking software that normally adds ANSI styling to suppress it by default. It applies when the variable exists and is not the empty string; its value does not matter. Thus `NO_COLOR=0` and `NO_COLOR=false` both disable default color.

These are environment preferences, not color-producing APIs. In Click, `style()` constructs a string containing ANSI codes; `echo()` decides whether codes in a string are kept or stripped when writing. `secho()` styles then delegates to `echo()`. `unstyle()` always removes styling codes.

## Practical examples

POSIX shell:

```sh
FORCE_COLOR=1 my-command
NO_COLOR=1 my-command
```

PowerShell:

```powershell
$env:FORCE_COLOR = "1"
my-command
$env:NO_COLOR = "1"
my-command
```

With the recommended policy, the first invocation requests color even if stdout is piped; the second suppresses it even in a color-capable terminal. If neither variable has a non-empty value, Click's current automatic TTY behavior remains the fallback. If both are non-empty, the recommendation in this package gives `NO_COLOR` priority; see [Environment Variable Precedence](ENVIRONMENT_VARIABLE_PRECEDENCE.md) for the standards conflict.