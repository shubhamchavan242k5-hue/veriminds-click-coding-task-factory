# Edge Cases

- **Empty variables:** `NO_COLOR=""` and `FORCE_COLOR=""` should be treated as unset under their conventions.
- **Arbitrary non-empty values:** `NO_COLOR=false` still disables color. Under force-color.org, `FORCE_COLOR=false`, `FORCE_COLOR=0`, whitespace, and unknown strings still force color because the standard checks presence plus non-emptiness, not truthiness.
- **Conflicting variables:** both non-empty; proposed resolution is NO_COLOR wins. This differs from force-color.org's sample and must be approved explicitly.
- **Explicit API choice:** `color=True`/`False` should beat environment values. Determine that explicit context `color` and inherited parent color preserve the same intent.
- **Nested command behavior:** Click child contexts inherit parent color when unspecified. An environment fallback should not be mistaken for an explicit parent value or freeze an inappropriate decision across a nested invocation.
- **TTY/non-TTY:** NO_COLOR should suppress even on a TTY; FORCE_COLOR should preserve even through pipes/files; otherwise current TTY/Jupyter behavior applies.
- **Stream selection:** verify stdout, stderr (`err=True`), explicit `file=`, `None` standard streams on Windows, and streams whose `isatty()` raises or is absent.
- **Pager writers:** pager streams may carry a `color` attribute and perform their own stripping; avoid double-stripping and verify explicit/env-derived values pass through consistently.
- **Byte output:** `echo()` bypasses ANSI transformation for byte/bytearray payloads. Do not corrupt bytes or imply that Click parses ANSI in byte streams.
- **`style()` and `unstyle()`:** environment selection is a write-time policy; `style()` still produces codes and `unstyle()` still removes codes.
- **Testing environment contamination:** clear both variables in baseline tests, and set them intentionally in each environment-specific test.
- **Windows rendering:** emitted ANSI sequences may be preserved by Click even if a particular terminal/consumer cannot render them; color policy is not a capability guarantee.