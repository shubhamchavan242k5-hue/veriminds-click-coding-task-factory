# Research and Novelty Audit — Feature 5: Async Command Support

**Audit date:** 2026-12-06  
**Target repository:** `https://github.com/pallets/click`  
**Required base commit:** `08b803cf32ceb2ae6a772c62d5da42757a897d44`  
**Local source verification:** clean Click checkout at the exact required commit.

## Decision

Basic `asyncio` command callbacks are technically feasible at this base commit and are not implemented by Click there. The capability is **not globally novel**: AsyncClick and per-callback wrappers already provide overlapping behavior, and upstream issue #2033 has explicitly proposed basic support. The distinct contribution of this task is a small implementation in stock Click, without adopting AsyncClick's asynchronous framework-wide API.

Proceed with a narrow, opt-in-by-callback-shape behavior: Click will recognize coroutine callbacks (including wrappers that preserve `__wrapped__`) and execute their awaitable results through `asyncio`; ordinary synchronous callbacks retain their existing direct path and return value. This is a useful base-Click capability but must not be described as a new async programming model or as parity with AsyncClick.

## Base-Commit Architecture Inspection

The requested commit is present locally and is the clean checkout's `HEAD`. Inspection of `src/click/core.py` at this commit found no imports or use of `asyncio`, `inspect.isawaitable`, or coroutine detection.

- `Context.invoke` (around lines 876–935) selects a callback, prepares command parameters and a child context when applicable, enters `augment_usage_errors` and the context, then calls the callback synchronously and returns its value unchanged.
- `Command.invoke` (around lines 1423–1437) delegates its callback to `ctx.invoke`.
- `Command.main` (around lines 1506–1675) owns synchronous command execution, Click exception reporting, `standalone_mode`, and process exit behavior.
- `Group.invoke` (around lines 2043–2109) invokes the group callback, creates child contexts, invokes subcommands, and applies result callbacks. Chained groups collect command results in order.

An `async def` callback currently returns a coroutine object at the synchronous callback boundary. Click does not await it, so its body does not execute and callers can see an un-awaited-coroutine warning. `Context.invoke` is the common path used by command callbacks, nested invocation, and group result callbacks; resolving awaitables there allows existing synchronous group dispatch to continue unchanged.

## Upstream and Third-Party Evidence

### Click issue #2033

The upstream issue [#2033, “Basic async support”](https://github.com/pallets/click/issues/2033) was created in 2021 as a continuation of issue #85. Its stated goal is the minimal use case of decorating a command with `@click.command()` and defining it with `async def`, rather than making Click's whole API asynchronous. It also discusses the trade-off between a built-in `asyncio` bridge and more extensive event-loop integrations.

The GitHub issue API was checked on 2026-12-06: issue #2033 was still **open**, had 23 comments, and was last updated 2026-08-08. Thus the feature is not already accepted/implemented upstream at the audit date; it is also clearly a long-standing proposal rather than an unclaimed idea. The exact base commit independently confirms the implementation gap.

### AsyncClick and wrappers

- [AsyncClick](https://github.com/click-contrib/asyncclick) is an existing Click fork that supports asynchronous commands and subcommands and integrates async APIs more broadly. Its documented behavior includes asynchronous `main` / `Context.invoke` and AnyIO backend support (including asyncio and Trio). It is a substantial overlap, not a feature to reproduce wholesale.
- The Click issue itself documents wrapping callbacks with `asyncio.run`. The [Safir Click guide](https://safir.lsst.io/user-guide/click.html) documents a `run_with_asyncio` decorator that uses `asyncio.run` for async handlers.
- These wrappers work around stock Click for individual callbacks, but require application-side decoration and do not provide Click's own automatic callback-result handling.

## Novelty Assessment

What already exists:

- Async command execution is available through AsyncClick.
- Users can bridge individual coroutine callbacks using wrappers such as `asyncio.run` decorators.
- The basic callback shape and proposed behavior are already described in upstream issue #2033.

What is missing from the selected base commit:

- Stock Click does not recognize or await coroutine/awaitable callback results.
- Users of stock Click must currently add a wrapper or depend on a fork to execute an async command callback.

Accordingly, the defensible novelty claim is **a first-party implementation for this exact Click base commit**, not a globally novel feature. The task is independently useful because it changes stock Click's behavior without depending on the other four factory features, but its design intentionally remains smaller than AsyncClick.

## Proposed API and Expected Behavior (Before Implementation)

No new decorator or dependency is proposed. Users define commands using the existing Click API:

```python
@click.command()
async def cli(name: str) -> str:
    await some_async_operation()
    return f"Hello, {name}!"
```

Expected behavior:

1. Click invokes callbacks with the same parsed arguments, options, defaults, and active context as before.
2. Synchronous callback results are returned unchanged and synchronous callbacks are not run through an event loop.
3. If a callback is a coroutine function (possibly behind a wrapper that preserves `__wrapped__`) and returns an awaitable, Click awaits it and supplies the resolved result to the existing `Command.main` / group result-processing path. A synchronous callback's returned awaitable remains unchanged.
4. Awaiting takes place while the relevant Click context and usage-error handling are active, so `click.get_current_context()`, `ctx.params`, and Click exception handling continue to work in a coroutine.
5. Async callback exceptions propagate through the same Click exception and `standalone_mode` handling used for synchronous callbacks. `ctx.exit(code)` keeps its normal exit-code behavior.
6. Existing synchronous group dispatch can invoke async group callbacks, async subcommands, chained commands, and async result callbacks sequentially; normal parameter parsing and context creation remain synchronous.
7. When `Context.invoke` is called from an already-running asyncio loop, an async result must be awaited by that caller; `asyncio.run` cannot be nested in that thread. This is an explicit bridge limitation, not support for embedding Click's synchronous `main` inside an event loop.

## Scope and Compatibility Risks

The implementation is limited to recognized coroutine callbacks dispatched through `Context.invoke`. It does not async-ify parameter callbacks, prompts, shell completion, resource cleanup, or the rest of Click's APIs; it does not add Trio/AnyIO support or accept an externally managed event loop in `Command.main`.

Synchronous callbacks and their return values, including awaitable objects returned as data, remain unchanged. Coroutine callbacks wrapped by decorators are recognized when the wrapper preserves `__wrapped__` (as Click's context decorators do); a custom wrapper that hides the coroutine function is not auto-detected. An async callback invoked from an already-running event loop must be explicitly awaited through the returned awaitable; a synchronous call to `Command.main` cannot drive that existing loop.

The base commit requires Python `>=3.11` (`pyproject.toml`). The implementation should use only standard-library asyncio APIs available from Python 3.11 onward and add no runtime dependency. The Harbor container should exercise the lowest supported version, Python 3.11; local validation on a different interpreter is not evidence of that matrix unless a 3.11 runtime is available.

## Harbor Format Evidence

Harbor v0.25.0's official [`hello-world/task.toml`](https://raw.githubusercontent.com/harbor-framework/harbor/v0.25.0/examples/tasks/hello-world/task.toml) uses `schema_version = "1.4"` and the `[task]`, `[metadata]`, `[verifier]`, `[agent]`, and `[environment]` sections. The v0.25.0 [`config.py`](https://github.com/harbor-framework/harbor/blob/v0.25.0/src/harbor/models/task/config.py) and [configuration reference](https://raw.githubusercontent.com/harbor-framework/harbor/v0.25.0/docs-mintlify/tasks/configuration.mdx) were also checked for supported fields. The package uses those schema-defined fields and the official shell-test convention of writing a numeric reward under `/logs/verifier/reward.txt`; the local verifier results are not represented as an actual Harbor run.

## Sources

- Click base commit: [08b803cf32ceb2ae6a772c62d5da42757a897d44](https://github.com/pallets/click/tree/08b803cf32ceb2ae6a772c62d5da42757a897d44)
- Click issue #2033: <https://github.com/pallets/click/issues/2033>
- Click issue #2033 API metadata: <https://api.github.com/repos/pallets/click/issues/2033>
- AsyncClick: <https://github.com/click-contrib/asyncclick>
- Safir's `asyncio` Click wrapper docs: <https://safir.lsst.io/user-guide/click.html>
- Harbor v0.25.0 task example: <https://raw.githubusercontent.com/harbor-framework/harbor/v0.25.0/examples/tasks/hello-world/task.toml>
- Harbor v0.25.0 test script example: <https://raw.githubusercontent.com/harbor-framework/harbor/v0.25.0/examples/tasks/hello-world/tests/test.sh>
- Harbor v0.25.0 task schema: <https://github.com/harbor-framework/harbor/blob/v0.25.0/src/harbor/models/task/config.py>