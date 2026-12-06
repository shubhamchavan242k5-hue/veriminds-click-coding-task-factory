# Add basic asyncio callback support to Click

Implement basic support for asynchronous command callbacks in the Click source tree at `/app`. The base revision is Click commit `08b803cf32ceb2ae6a772c62d5da42757a897d44`.

## Requirements

- An `async def` callback declared with the existing `@click.command()` API must execute and be awaited when invoked as a normal command-line command.
- Await callback results before returning from `Command.main(..., standalone_mode=False)` or passing results to group result callbacks.
- Preserve parsed parameters, defaults, `ctx.params`, `click.get_current_context()`, Click exceptions, and `ctx.exit(code)` behavior during asynchronous execution.
- Async and synchronous callbacks must coexist in groups and chained commands. Existing synchronous callbacks and their ordinary return values must continue to work unchanged.
- Await recognized coroutine callbacks, including callbacks wrapped with `functools.wraps` or Click's context decorators. Preserve the existing return value of synchronous callbacks, even when that value is awaitable. Do not add a runtime dependency or redesign Click's command/context APIs.
- Add deterministic tests for async callback execution, results, errors, exit behavior, context/parameters, nested commands, mixed sync/async commands, and synchronous regressions.
- Document the behavior and compatibility limits. Click supports Python 3.11 and newer at this base commit.

Keep the implementation focused on callback invocation. Do not add AnyIO/Trio support, make parameter callbacks asynchronous, or change the four other feature packages in the task-factory project. When `Context.invoke` is used from inside an already-running event loop, the caller must await an async result; `asyncio.run` cannot be nested in that thread.