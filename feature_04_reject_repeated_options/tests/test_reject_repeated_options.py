import pytest

import click

def test_reject_repeated_option(runner):
    @click.command()
    @click.option("--item", reject_repeated=True)
    def cli(item):
        click.echo(item)

    result = runner.invoke(cli, ["--item", "first", "--item", "second"])
    assert result.exit_code == 2
    assert "may only be used once" in result.output


def test_reject_repeated_option_aliases(runner):
    @click.command()
    @click.option("--item", "-i", reject_repeated=True)
    def cli(item):
        click.echo(item)

    result = runner.invoke(cli, ["-i", "first", "--item", "second"])
    assert result.exit_code == 2
    assert "may only be used once" in result.output


def test_reject_repeated_flag(runner):
    @click.command()
    @click.option("--verbose", is_flag=True, reject_repeated=True)
    def cli(verbose):
        click.echo(verbose)

    result = runner.invoke(cli, ["--verbose", "--verbose"])
    assert result.exit_code == 2
    assert "may only be used once" in result.output


def test_repeated_option_allowed_by_default(runner):
    @click.command()
    @click.option("--item")
    def cli(item):
        click.echo(item)

    result = runner.invoke(cli, ["--item", "first", "--item", "second"])
    assert result.exit_code == 0
    assert result.output == "second\n"


@pytest.mark.parametrize("kwargs", [{"multiple": True}, {"count": True}])
def test_reject_repeated_invalid_combinations(kwargs):
    with pytest.raises(TypeError, match=r"reject_repeated.*not valid with|'reject_repeated' is not valid with"):
        click.Option(["--item"], reject_repeated=True, **kwargs)
