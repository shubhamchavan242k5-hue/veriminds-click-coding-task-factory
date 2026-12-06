import asyncio

from click.testing import CliRunner

import click


def test_async_command_runs_and_returns():
    called = []

    @click.command()
    @click.option("--name", default="World")
    async def cli(name):
        await asyncio.sleep(0)
        called.append(name)
        click.echo(f"Hello, {name}!")
        return "finished"

    result = CliRunner().invoke(cli, ["--name", "Click"])

    assert result.exit_code == 0
    assert result.output == "Hello, Click!\n"
    assert called == ["Click"]


def test_async_callback_return_value():
    @click.command()
    @click.option("--value", type=int, default=3)
    async def cli(value):
        await asyncio.sleep(0)
        return value * 2

    result = CliRunner().invoke(cli, ["--value", "21"], standalone_mode=False)

    assert result.exception is None
    assert result.return_value == 42


def test_async_exception_propagates():
    class CallbackError(Exception):
        pass

    @click.command()
    async def cli():
        await asyncio.sleep(0)
        raise CallbackError("callback failed")

    result = CliRunner().invoke(cli, standalone_mode=False)

    assert isinstance(result.exception, CallbackError)
    assert str(result.exception) == "callback failed"


def test_click_exception_from_async_command_uses_click_exit_code():
    @click.command()
    async def cli():
        await asyncio.sleep(0)
        raise click.ClickException("async failure")

    result = CliRunner().invoke(cli)

    assert result.exit_code == 1
    assert result.output == "Error: async failure\n"


def test_async_command_exit_code():
    @click.command()
    async def cli():
        await asyncio.sleep(0)
        click.echo("before exit")
        click.get_current_context().exit(7)

    result = CliRunner().invoke(cli)

    assert result.exit_code == 7
    assert result.output == "before exit\n"


def test_async_callback_has_click_context_and_parameters():
    @click.command()
    @click.option("--count", type=int, required=True)
    @click.pass_context
    async def cli(ctx, count):
        await asyncio.sleep(0)
        assert click.get_current_context() is ctx
        click.echo(f"{ctx.params['count']}:{count}")

    result = CliRunner().invoke(cli, ["--count", "8"])

    assert result.exit_code == 0
    assert result.output == "8:8\n"


def test_nested_async_group_and_command():
    calls = []

    @click.group()
    @click.pass_context
    async def cli(ctx):
        await asyncio.sleep(0)
        assert click.get_current_context() is ctx
        calls.append("group")

    @cli.command()
    @click.argument("value")
    @click.pass_context
    async def child(ctx, value):
        await asyncio.sleep(0)
        assert click.get_current_context() is ctx
        assert ctx.parent is not None
        calls.append("child")
        click.echo(f"{value}:{ctx.parent.info_name}")

    result = CliRunner().invoke(cli, ["child", "nested"])

    assert result.exit_code == 0
    assert result.output == "nested:cli\n"
    assert calls == ["group", "child"]


def test_mixed_sync_and_async_chain():
    @click.group(chain=True)
    def cli():
        pass

    @cli.command("sync")
    def sync_command():
        return "sync-result"

    @cli.command("async")
    async def async_command():
        await asyncio.sleep(0)
        return "async-result"

    @cli.result_callback()
    def process_results(results):
        click.echo("|".join(results))

    result = CliRunner().invoke(cli, ["sync", "async"])

    assert result.exit_code == 0
    assert result.output == "sync-result|async-result\n"


def test_async_result_callback():
    @click.group(invoke_without_command=True)
    def cli():
        return "command-result"

    @cli.result_callback()
    async def process_result(result):
        await asyncio.sleep(0)
        return f"{result}:processed"

    result = CliRunner().invoke(cli, standalone_mode=False)

    assert result.exception is None
    assert result.return_value == "command-result:processed"


def test_context_invoke_awaits_nested_async_callback():
    @click.command()
    @click.pass_context
    async def child(ctx):
        await asyncio.sleep(0)
        assert click.get_current_context() is ctx
        return ctx.info_name

    @click.command()
    @click.pass_context
    async def cli(ctx):
        value = await ctx.invoke(child)
        click.echo(value)

    result = CliRunner().invoke(cli)

    assert result.exit_code == 0
    assert result.output == "child\n"


def test_sync_callback_returning_awaitable_is_unchanged():
    class CallbackAwaitable:
        def __await__(self):
            raise AssertionError("synchronous callback result must not be awaited")

    expected = CallbackAwaitable()

    @click.command()
    def cli():
        return expected

    result = CliRunner().invoke(cli, standalone_mode=False)

    assert result.exception is None
    assert result.return_value is expected


def test_sync_command_compatibility():
    @click.command()
    @click.option("--value", type=int, default=4)
    def cli(value):
        return value * 2

    result = CliRunner().invoke(cli, ["--value", "21"], standalone_mode=False)

    assert result.exception is None
    assert result.return_value == 42


def test_sync_exception_propagates():
    class CallbackError(Exception):
        pass

    @click.command()
    def cli():
        raise CallbackError("sync callback failed")

    result = CliRunner().invoke(cli, standalone_mode=False)

    assert isinstance(result.exception, CallbackError)
    assert str(result.exception) == "sync callback failed"