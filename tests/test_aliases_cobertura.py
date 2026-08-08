"""Cobertura para el símbolo público ``commit`` de ``examples.aliases.aliases``.

``commit`` es un comando Click (registrado vía ``@cli.command()``) que
imprime ``"Commit"`` cuando se invoca.  Estos tests lo ejercitan tanto en
su ruta normal como en un caso de borde (argumento inesperado).
"""

from __future__ import annotations

from examples.aliases.aliases import cli
from examples.aliases.aliases import commit


def test_commit(runner):
    """Caso normal: invocar ``commit`` sin argumentos imprime ``Commit``."""
    result = runner.invoke(commit, [])
    assert result.exit_code == 0
    assert result.output == "Commit\n"


def test_commit_via_cli(runner):
    """``commit`` también es accesible como subcomando del grupo ``cli``."""
    result = runner.invoke(cli, ["commit"])
    assert result.exit_code == 0
    assert "Commit" in result.output


def test_commit_unexpected_extra_argument(runner):
    """Caso de borde: ``commit`` no acepta argumentos posicionales.

    Pasar un argumento extra debe provocar un error de parsing (exit_code 2)
    con el mensaje estándar de Click.
    """
    result = runner.invoke(commit, ["unexpected"])
    assert result.exit_code == 2
    assert "Got unexpected extra argument" in result.output


def test_commit_help(runner):
    """Caso de borde: ``--help`` muestra la ayuda del comando ``commit``."""
    result = runner.invoke(commit, ["--help"])
    assert result.exit_code == 0
    assert "Commits pending changes." in result.output
