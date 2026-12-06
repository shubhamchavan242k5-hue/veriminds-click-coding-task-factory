import json

import click
from click.testing import CliRunner


def _parse_json_error(result):
    """Assert stderr is exactly one JSON object and return it."""
    assert result.stdout == ""
    stderr = result.stderr
    assert stderr.endswith("\n")
    # exactly one JSON object (single trailing newline, no extra lines)
    assert stderr.count("\n") == 1
    payload = json.loads(stderr)
    assert isinstance(payload, dict)
    return payload


def _assert_common(payload, *, kind, exit_code, command_path, message=None):
    assert payload["kind"] == kind
    assert payload["exit_code"] == exit_code
    assert payload["command_path"] == command_path
    assert isinstance(payload["message"], str)
    if message is not None:
        assert payload["message"] == message
    # no traceback / internal leakage
    assert "Traceback" not in payload["message"]
    assert "traceback" not in payload.get("hint", "").lower()


class TestJsonErrorProtocolSchema:
    def test_missing_option_emits_json_schema(self):
        @click.command("greet", context_settings={"error_format": "json"})
        @click.option("--name", required=True)
        def greet(name):
            click.echo(f"Hello {name}")

        runner = CliRunner()
        result = runner.invoke(greet, [])

        assert result.exit_code == 2
        payload = _parse_json_error(result)
        _assert_common(
            payload,
            kind="MissingParameter",
            exit_code=2,
            command_path="greet",
        )
        assert "--name" in payload["message"]
        assert "param" in payload
        assert "name" in payload["param"]
        assert "hint" in payload
        assert "greet --help" in payload["hint"]

    def test_json_output_is_valid_utf8_and_parseable(self):
        @click.command("app", context_settings={"error_format": "json"})
        @click.option("--name", required=True)
        def app(name):
            click.echo(name)

        result = CliRunner().invoke(app, [])
        # stderr is text here; ensure it is valid JSON and round-trips
        payload = json.loads(result.stderr)
        assert payload["kind"] == "MissingParameter"
        # no extra output on stdout
        assert result.stdout == ""


class TestErrorCoverage:
    def test_usage_error(self):
        @click.command("cmd", context_settings={"error_format": "json"})
        def cmd():
            raise click.UsageError("bad usage")

        result = CliRunner().invoke(cmd, [])
        assert result.exit_code == 2
        payload = _parse_json_error(result)
        _assert_common(payload, kind="UsageError", exit_code=2, command_path="cmd", message="bad usage")
        assert payload.get("hint")

    def test_bad_parameter_invalid_value(self):
        @click.command("cmd", context_settings={"error_format": "json"})
        @click.option("--count", type=int)
        def cmd(count):
            click.echo(count)

        result = CliRunner().invoke(cmd, ["--count", "nope"])
        assert result.exit_code == 2
        payload = _parse_json_error(result)
        _assert_common(payload, kind="BadParameter", exit_code=2, command_path="cmd")
        assert "count" in payload["message"].lower() or "nope" in payload["message"].lower()
        assert "param" in payload
        assert "count" in payload["param"]

    def test_missing_argument(self):
        @click.command("cmd", context_settings={"error_format": "json"})
        @click.argument("name")
        def cmd(name):
            click.echo(name)

        result = CliRunner().invoke(cmd, [])
        assert result.exit_code == 2
        payload = _parse_json_error(result)
        _assert_common(payload, kind="MissingParameter", exit_code=2, command_path="cmd")
        assert "param" in payload
        assert "name" in payload["param"].lower() or "NAME" in payload["param"]

    def test_click_exception(self):
        @click.command("cmd", context_settings={"error_format": "json"})
        def cmd():
            raise click.ClickException("something went wrong")

        result = CliRunner().invoke(cmd, [])
        assert result.exit_code == 1
        payload = _parse_json_error(result)
        _assert_common(
            payload,
            kind="ClickException",
            exit_code=1,
            command_path="cmd",
            message="something went wrong",
        )
        assert "param" not in payload

    def test_abort(self):
        @click.command("cmd", context_settings={"error_format": "json"})
        def cmd():
            raise click.Abort()

        result = CliRunner().invoke(cmd, [])
        assert result.exit_code == 1
        payload = _parse_json_error(result)
        _assert_common(payload, kind="Abort", exit_code=1, command_path="cmd")
        assert "Aborted" in payload["message"]
        assert "param" not in payload
        assert "Traceback" not in result.stderr


class TestNestedAndContext:
    def test_nested_command_path(self):
        @click.group("cli", context_settings={"error_format": "json"})
        def cli():
            pass

        @cli.group("db")
        def db():
            pass

        @db.command("drop")
        @click.option("--force", is_flag=True)
        def drop(force):
            if not force:
                raise click.UsageError("Refusing to drop without --force")

        result = CliRunner().invoke(cli, ["db", "drop"])
        assert result.exit_code == 2
        payload = _parse_json_error(result)
        _assert_common(payload, kind="UsageError", exit_code=2, command_path="cli db drop")
        assert payload["message"] == "Refusing to drop without --force"

    def test_nested_missing_option(self):
        @click.group(context_settings={"error_format": "json"})
        def cli():
            pass

        @cli.command()
        @click.option("--count", type=int, required=True)
        def sub(count):
            click.echo(count)

        result = CliRunner().invoke(cli, ["sub"])
        assert result.exit_code == 2
        payload = _parse_json_error(result)
        assert payload["command_path"] == "cli sub"
        assert payload["kind"] == "MissingParameter"


class TestOutputBehavior:
    def test_stdout_unchanged_on_error(self):
        @click.command("cmd", context_settings={"error_format": "json"})
        @click.option("--name", required=True)
        def cmd(name):
            click.echo(f"NAME={name}")

        result = CliRunner().invoke(cmd, [])
        assert result.stdout == ""
        payload = _parse_json_error(result)
        assert payload["kind"] == "MissingParameter"

    def test_existing_stdout_preserved_before_error(self):
        @click.group("cli", context_settings={"error_format": "json"})
        def cli():
            pass

        @cli.command("sub")
        def sub():
            click.echo("before")
            raise click.ClickException("boom")

        result = CliRunner().invoke(cli, ["sub"])
        assert result.exit_code == 1
        # stdout should contain the normal output
        assert "before" in result.stdout
        # stderr should be the JSON error only
        payload = json.loads(result.stderr)
        assert payload["message"] == "boom"

    def test_exactly_one_json_object(self):
        @click.command("cmd", context_settings={"error_format": "json"})
        @click.option("--name", required=True)
        def cmd(name):
            click.echo(name)

        result = CliRunner().invoke(cmd, [])
        lines = [line for line in result.stderr.splitlines() if line.strip()]
        assert len(lines) == 1
        json.loads(lines[0])


class TestUnicodeAndSpecialChars:
    def test_unicode_message_and_param(self):
        @click.command("café", context_settings={"error_format": "json"})
        def cmd():
            raise click.ClickException(" Ünïcödé error — 💥 ")

        result = CliRunner().invoke(cmd, [])
        assert result.exit_code == 1
        payload = _parse_json_error(result)
        assert payload["command_path"] == "café"
        assert payload["message"] == " Ünïcödé error — 💥 "
        # JSON must be parseable and preserve characters
        assert "💥" in result.stderr

    def test_special_characters_in_bad_value(self):
        @click.command("cmd", context_settings={"error_format": "json"})
        @click.argument("name", type=click.Choice(["ok"]))
        def cmd(name):
            click.echo(name)

        result = CliRunner().invoke(cmd, ['"bad\nline"'])
        assert result.exit_code == 2
        payload = _parse_json_error(result)
        assert payload["kind"] in ("BadParameter", "UsageError")
        # must be valid JSON despite quotes/newline-like content
        json.loads(result.stderr)


class TestBackwardCompatibility:
    def test_default_text_output_unchanged(self):
        @click.command("cmd")
        @click.option("--name", required=True)
        def cmd(name):
            click.echo(name)

        result = CliRunner().invoke(cmd, [])
        assert result.exit_code == 2
        # default mode should NOT emit JSON
        assert not result.stderr.lstrip().startswith("{")
        assert "Missing option '--name'" in result.stderr
        assert "Try 'cmd --help' for help." in result.stderr

    def test_default_text_for_click_exception_unchanged(self):
        @click.command("cmd")
        def cmd():
            raise click.ClickException("boom")

        result = CliRunner().invoke(cmd, [])
        assert result.exit_code == 1
        assert result.stderr.strip() == "Error: boom"

    def test_default_text_abort_unchanged(self):
        @click.command("cmd")
        def cmd():
            raise click.Abort()

        result = CliRunner().invoke(cmd, [])
        assert result.exit_code == 1
        assert result.stderr.strip() == "Aborted!"


class TestStandaloneAndCustomExceptions:
    def test_non_standalone_propagates_exception(self):
        @click.command("cmd", context_settings={"error_format": "json"})
        @click.option("--name", required=True)
        def cmd(name):
            click.echo(name)

        runner = CliRunner()
        result = runner.invoke(cmd, [], standalone_mode=False)
        assert result.exit_code != 0
        assert isinstance(result.exception, click.MissingParameter)
        # no JSON should have been emitted because exception propagated
        assert result.stderr == ""

    def test_custom_click_exception_subclass(self):
        class MyError(click.ClickException):
            exit_code = 7

            def format_message(self):
                return f"CUSTOM:{self.message}"

        @click.command("cmd", context_settings={"error_format": "json"})
        def cmd():
            raise MyError("oh no")

        result = CliRunner().invoke(cmd, [])
        assert result.exit_code == 7
        payload = _parse_json_error(result)
        _assert_common(payload, kind="MyError", exit_code=7, command_path="cmd")
        assert payload["message"] == "CUSTOM:oh no"

    def test_custom_exception_exit_code_preserved(self):
        class MyUsage(click.UsageError):
            exit_code = 9

        @click.command("cmd", context_settings={"error_format": "json"})
        def cmd():
            raise MyUsage("bad")

        result = CliRunner().invoke(cmd, [])
        assert result.exit_code == 9
        payload = _parse_json_error(result)
        assert payload["kind"] == "MyUsage"
        assert payload["exit_code"] == 9

    def test_no_traceback_in_json_mode(self):
        @click.command("cmd", context_settings={"error_format": "json"})
        def cmd():
            raise click.ClickException("fail")

        result = CliRunner().invoke(cmd, [])
        assert "Traceback" not in result.stderr
        assert "Traceback" not in result.stdout
        payload = _parse_json_error(result)
        assert payload["message"] == "fail"


class TestNoArgsAndHelp:
    def test_no_args_is_help_in_json_mode(self):
        @click.command("cmd", context_settings={"error_format": "json"}, no_args_is_help=True)
        @click.option("--name")
        def cmd(name):
            click.echo(name)

        result = CliRunner().invoke(cmd, [])
        assert result.exit_code == 2
        # In JSON mode, the error should still be structured JSON (not plain help text)
        payload = json.loads(result.stderr)
        assert payload["exit_code"] == 2
        assert payload["command_path"] == "cmd"
        assert isinstance(payload["message"], str)
        assert result.stdout == ""

    def test_help_option_still_works_normally(self):
        @click.command("cmd", context_settings={"error_format": "json"})
        @click.option("--name")
        def cmd(name):
            """A helpful command."""
            click.echo(name)

        result = CliRunner().invoke(cmd, ["--help"])
        assert result.exit_code == 0
        # normal help output, not JSON error
        assert "Usage:" in result.stdout
        assert "A helpful command." in result.stdout
