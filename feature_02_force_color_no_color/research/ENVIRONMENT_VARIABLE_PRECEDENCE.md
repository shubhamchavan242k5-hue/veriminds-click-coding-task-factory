# Environment Variable Precedence

## Recommended policy

Apply the following order when Click resolves an unspecified color preference:

1. **Explicit developer/API choice:** an explicit `color=True` or `color=False`, including an explicitly configured `Context.color`, wins. `True` preserves ANSI codes; `False` strips them. This preserves Click's existing contract and lets a specific application decision override ambient defaults.
2. **Non-empty `NO_COLOR`:** disable color. Any non-empty string counts, including `0`, `false`, or arbitrary text. An empty value is treated as unset.
3. **Non-empty `FORCE_COLOR`:** enable color even for non-TTY output. Under the published FORCE_COLOR convention, any non-empty value counts, including `0` and invalid/unrecognized strings. An empty value is treated as unset.
4. **Automatic detection:** with neither effective environment setting, retain Click's current TTY/Jupyter logic.

When `NO_COLOR` and `FORCE_COLOR` are both non-empty and no explicit API/context choice exists, this package recommends **`NO_COLOR` wins**. That gives the opt-out a predictable safety/readability priority. This is a deliberate recommendation, not an agreement already shared by all implementations.

## Standards and compatibility caveat

The [NO_COLOR convention](https://no-color.org/) says a non-empty variable prevents default color and that per-instance command-line arguments/user configuration may override it. The [FORCE_COLOR convention](https://force-color.org/) says any non-empty value forces color; its sample implementation checks `NO_COLOR` and then checks `FORCE_COLOR`, so `FORCE_COLOR` wins when both are non-empty. The conventions do not establish a universally adopted conflict rule. Click Extra documents a further variation: its false-like `FORCE_COLOR` values (including `0`) turn color off, and when variables disagree its documented policy lets the setting that turns color on win.

The recommendation here prioritizes `NO_COLOR` over `FORCE_COLOR` because it is an explicit opt-out. Before implementation, the team should approve this conflict rule and whether strict conformance to the FORCE_COLOR sample (force wins) is more important. Do not silently interpret `FORCE_COLOR=0` as off while claiming conformance to force-color.org.

This precedence has appeared in an unmerged Click proposal: [PR #3568](https://github.com/pallets/click/pull/3568) chose explicit argument/context first, then `NO_COLOR`, then `FORCE_COLOR`, with empty values ignored. A later unmerged [PR #3845](https://github.com/pallets/click/pull/3845) included a broader `PYTHON_COLORS` proposal and treated `FORCE_COLOR=0` as disabling color. These are historical proposals, not behavior in the audited base commit or accepted upstream contracts.

## Behavior matrix

| Explicit `color` / context | `NO_COLOR` | `FORCE_COLOR` | Recommended result |
|---|---|---|---|
| `True` | any | any | Keep ANSI color |
| `False` | any | any | Strip ANSI color |
| Unset | non-empty | any | Disable color |
| Unset | unset or empty | non-empty | Enable color, even when non-TTY |
| Unset | unset or empty | unset or empty | Use Click's TTY/Jupyter autodetection |

Non-interactive output follows the same order: an explicit true or non-empty force request preserves ANSI, non-empty `NO_COLOR` disables it, and otherwise Click's automatic non-TTY behavior strips it. The variables control Click's default ANSI handling; they cannot guarantee that a downstream consumer supports ANSI.