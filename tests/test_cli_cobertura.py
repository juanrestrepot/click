import sys
from pathlib import Path

import click
from click.testing import CliRunner

# The ``complex`` example lives under ``examples/complex`` and is not an
# installed package, so add that directory to ``sys.path`` before importing.
_EXAMPLE_ROOT = str(Path(__file__).resolve().parent.parent / "examples" / "complex")
if _EXAMPLE_ROOT not in sys.path:
    sys.path.insert(0, _EXAMPLE_ROOT)

from complex.cli import cli  # noqa: E402
from complex.cli import ComplexCLI  # noqa: E402


def test_complexcli(runner: CliRunner) -> None:
    """``ComplexCLI`` is a ``click.Group`` subclass and the decorated ``cli``
    command is an instance of it.  Invoking a known subcommand runs it and
    reports its output.
    """
    assert isinstance(cli, ComplexCLI)
    assert isinstance(cli, click.Group)

    result = runner.invoke(cli, ["status"])
    assert result.exit_code == 0
    assert result.exception is None
    # ``cmd_status`` logs ``"Changed files: none"`` to stderr, which the
    # ``CliRunner`` mixes into ``output``.
    assert "Changed files: none" in result.output


def test_complexcli_help_lists_subcommands(runner: CliRunner) -> None:
    """The auto-generated help of the ``ComplexCLI`` group lists the
    subcommands discovered from the ``commands`` plugin folder.
    """
    result = runner.invoke(cli, ["--help"])
    assert result.exit_code == 0
    assert "init" in result.output
    assert "status" in result.output


def test_complexcli_list_commands_sorted() -> None:
    """``list_commands`` discovers ``cmd_*.py`` modules and returns their
    names sorted alphabetically.
    """
    ctx = click.Context(cli)
    commands = cli.list_commands(ctx)
    assert commands == sorted(commands)
    assert "init" in commands
    assert "status" in commands


def test_complexcli_unknown_command(runner: CliRunner) -> None:
    """Border case: an unknown subcommand makes Click exit with a usage
    error instead of silently succeeding.
    """
    result = runner.invoke(cli, ["does-not-exist"])
    assert result.exit_code == 2
    assert "No such command" in result.output


def test_complexcli_get_command_missing_returns_none() -> None:
    """Border case: ``get_command`` swallows the ``ImportError`` raised for
    a non-existent plugin and returns ``None`` instead of propagating.
    """
    ctx = click.Context(cli)
    assert cli.get_command(ctx, "does-not-exist") is None
