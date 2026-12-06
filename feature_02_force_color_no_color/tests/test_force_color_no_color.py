import click
from click.testing import CliRunner


def test_force_color_forces_color_when_not_tty(monkeypatch):
    monkeypatch.setenv("FORCE_COLOR", "1")
    monkeypatch.delenv("NO_COLOR", raising=False)

    @click.command()
    def cmd():
        click.secho("hello", fg="red")

    result = CliRunner().invoke(cmd, color=None)
    assert result.exit_code == 0
    assert "\x1b[31m" in result.output
    assert "hello" in result.output


def test_force_color_empty_string_forces_color(monkeypatch):
    monkeypatch.setenv("FORCE_COLOR", "")
    monkeypatch.delenv("NO_COLOR", raising=False)

    @click.command()
    def cmd():
        click.secho("hello", fg="green")

    result = CliRunner().invoke(cmd, color=None)
    assert "\x1b[32mhello\x1b[0m" in result.output


def test_force_color_zero_disables_forcing(monkeypatch):
    monkeypatch.setenv("FORCE_COLOR", "0")
    monkeypatch.delenv("NO_COLOR", raising=False)

    @click.command()
    def cmd():
        click.secho("hello", fg="red")

    result = CliRunner().invoke(cmd, color=None)
    assert result.exit_code == 0
    assert "\x1b[" not in result.output
    assert result.output == "hello\n"


def test_no_color_non_empty_disables_default_color(monkeypatch):
    monkeypatch.setenv("NO_COLOR", "1")
    monkeypatch.delenv("FORCE_COLOR", raising=False)

    @click.command()
    def cmd():
        click.secho("hello", fg="red")

    result = CliRunner().invoke(cmd, color=None)
    assert result.exit_code == 0
    assert "\x1b[" not in result.output
    assert result.output == "hello\n"


def test_no_color_empty_string_does_not_disable(monkeypatch):
    # Per no-color.org: only present and NOT empty string disables.
    monkeypatch.setenv("NO_COLOR", "")
    monkeypatch.setenv("FORCE_COLOR", "1")

    @click.command()
    def cmd():
        click.secho("hello", fg="red")

    result = CliRunner().invoke(cmd, color=None)
    assert "\x1b[31m" in result.output


def test_no_color_overrides_force_color(monkeypatch):
    monkeypatch.setenv("NO_COLOR", "1")
    monkeypatch.setenv("FORCE_COLOR", "1")

    @click.command()
    def cmd():
        click.secho("hello", fg="red")

    result = CliRunner().invoke(cmd, color=None)
    assert result.exit_code == 0
    assert "\x1b[" not in result.output
    assert result.output == "hello\n"


def test_explicit_color_true_overrides_no_color(monkeypatch):
    monkeypatch.setenv("NO_COLOR", "1")
    monkeypatch.delenv("FORCE_COLOR", raising=False)

    @click.command()
    def cmd():
        click.echo(click.style("hello", fg="red"), color=True)

    result = CliRunner().invoke(cmd)
    assert "\x1b[31m" in result.output


def test_explicit_color_false_overrides_force_color(monkeypatch):
    monkeypatch.setenv("FORCE_COLOR", "1")
    monkeypatch.delenv("NO_COLOR", raising=False)

    @click.command()
    def cmd():
        click.echo(click.style("hello", fg="red"), color=False)

    result = CliRunner().invoke(cmd)
    assert "\x1b[" not in result.output
    assert result.output == "hello\n"


def test_default_auto_detection_unchanged_without_env(monkeypatch):
    monkeypatch.delenv("NO_COLOR", raising=False)
    monkeypatch.delenv("FORCE_COLOR", raising=False)

    @click.command()
    def cmd():
        click.secho("hello", fg="red")

    result = CliRunner().invoke(cmd, color=None)
    # CliRunner is not a TTY by default, so colors should be stripped.
    assert result.exit_code == 0
    assert "\x1b[" not in result.output
    assert result.output == "hello\n"


def test_context_color_respected_over_env(monkeypatch):
    monkeypatch.setenv("NO_COLOR", "1")
    monkeypatch.delenv("FORCE_COLOR", raising=False)

    @click.command()
    @click.pass_context
    def cmd(ctx):
        # Simulate an explicit context color decision.
        ctx.color = True
        click.secho("hello", fg="red")

    result = CliRunner().invoke(cmd, color=None)
    assert "\x1b[31m" in result.output


def test_echo_respects_force_color(monkeypatch):
    monkeypatch.setenv("FORCE_COLOR", "1")
    monkeypatch.delenv("NO_COLOR", raising=False)

    @click.command()
    def cmd():
        click.echo(click.style("hello", fg="blue"))

    result = CliRunner().invoke(cmd)
    assert "\x1b[34m" in result.output
