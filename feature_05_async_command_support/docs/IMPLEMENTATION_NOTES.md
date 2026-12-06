# Implementation Notes — Async Command Support

## Scope

The reference change is confined to the callback invocation boundary. It adds no runtime dependency and does not change `Command.main`, parsing, parameter processing, or group dispatch into asynchronous APIs.

## Source Changes in the Independent Patch

- `src/click/core.py`: `Context.invoke` recognizes coroutine functions with `inspect.iscoroutinefunction(inspect.unwrap(callback))`. The `ValueError` fallback preserves callbacks with malformed `__wrapped__` chains.
- Awaitable results from recognized coroutine callbacks are awaited using `asyncio.run` when there is no running loop. `asyncio` is imported only in this branch, preserving Click's lightweight import behavior for synchronous users.
- The await wrapper re-enters the relevant context and usage-error handling while the coroutine runs. This preserves current-context lookup, parameters, Click exceptions, and exit behavior.
- When `Context.invoke` is called under an already-running event loop, it returns an awaitable for the caller to await rather than attempting a nested `asyncio.run`.
- `docs/commands.md` describes the API and limitations, `CHANGES.md` records the feature, and `tests/test_async.py` adds in-tree regression tests.

## Compatibility Decisions

Only recognized coroutine callbacks are automatically awaited. A synchronous callback that returns an awaitable keeps returning that exact value, preserving prior Click behavior. Click's context decorators and wrappers using `functools.wraps` are recognized through `__wrapped__`; a custom wrapper that hides the coroutine function is not auto-detected.

Synchronous command entry points cannot drive an event loop already running in the same thread. An async caller using `Context.invoke` must await its result; integrating `Command.main` into an existing event loop, AnyIO/Trio, async prompts, async parameter callbacks, async completion, and asynchronous resource cleanup are outside this feature.

## Python Compatibility

The base commit requires Python `>=3.11`. The implementation uses stdlib `inspect` and lazily imports stdlib `asyncio`; validation used Python 3.11.3. No separate Python 3.12+ matrix was run.