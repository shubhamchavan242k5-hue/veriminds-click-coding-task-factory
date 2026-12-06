import json

import pytest

import click
from click.core import Command
from click.core import Group
from click.shell_completion import CompletionItem
from click.shell_completion import shell_complete

try:
    from click.shell_completion import NushellComplete
except ImportError:  # Click < 8.6.0 / base without Nushell support
    NushellComplete = None

def test_nushell_source_preserves_existing_completer():
    cli = Group("cli", commands=[Command("a")])
    result = shell_complete(cli, {}, "cli", "_CLI_COMPLETE", "nushell_source")
    assert result == 0


def test_nushell_source_script(runner):
    cli = Group("cli", commands=[Command("a"), Command("b")])
    result = runner.invoke(cli, env={"_CLI_COMPLETE": "nushell_source"})
    assert "old_external_completer" in result.output
    assert "click_external_completer" in result.output
    assert "COMP_WORDS" in result.output
    assert "from json" in result.output


@pytest.mark.parametrize(
    ("command", "expected"),
    [
        (["cli", ""], ([], "")),
        (["cli", "a"], ([], "a")),
        (["cli", "sub", "--na"], (["sub"], "--na")),
        (["cli", "sub", "two words"], (["sub"], "two words")),
    ],
)
def test_nushell_get_completion_args(monkeypatch, command, expected):
    monkeypatch.setenv("COMP_WORDS", json.dumps(command))
    comp = NushellComplete(Command("cli"), {}, "cli", "_CLI_COMPLETE")
    assert comp.get_completion_args() == expected


def test_nushell_format_completion():
    comp = NushellComplete(Command("cli"), {}, "cli", "_CLI_COMPLETE")
    item = CompletionItem("hello world", help="A greeting")
    assert json.loads(comp.format_completion(item)) == {
        "value": "hello world",
        "description": "A greeting",
    }


def test_nushell_format_completion_without_help():
    comp = NushellComplete(Command("cli"), {}, "cli", "_CLI_COMPLETE")
    assert json.loads(comp.format_completion(CompletionItem("--help"))) == {
        "value": "--help",
    }


def test_nushell_complete_returns_json_array(monkeypatch):
    monkeypatch.setenv("COMP_WORDS", json.dumps(["cli", ""]))
    cli = Group("cli", commands=[Command("alpha"), Command("beta", help="Second")])
    comp = NushellComplete(cli, {}, "cli", "_CLI_COMPLETE")
    result = json.loads(comp.complete())
    assert result == [
        {"value": "alpha"},
        {"value": "beta", "description": "Second"},
    ]


def test_nushell_registered():
    assert click.shell_completion.get_completion_class("nushell") is NushellComplete
