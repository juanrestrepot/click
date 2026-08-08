"""Tests for the ``mine`` command group in ``examples/naval/naval.py``."""

from __future__ import annotations

import os
import sys

# Ensure the project root is on sys.path so ``examples.naval.naval`` resolves.
_PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _PROJECT_ROOT not in sys.path:
    sys.path.insert(0, _PROJECT_ROOT)

from examples.naval.naval import mine  # noqa: E402


def test_mine(runner):
    """Normal case: ``mine --help`` lists the available subcommands."""
    result = runner.invoke(mine, ["--help"])
    assert result.exit_code == 0
    assert not result.exception
    assert "Manages mines." in result.output
    assert "set" in result.output
    assert "remove" in result.output


def test_mine_set(runner):
    """Normal case: ``mine set`` echoes the coordinates and default type."""
    result = runner.invoke(mine, ["set", "1.0", "2.0"])
    assert result.exit_code == 0
    assert not result.exception
    assert "Set moored mine at 1.0,2.0" in result.output


def test_mine_set_drifting(runner):
    """Normal case: ``mine set --drifting`` uses the drifting type."""
    result = runner.invoke(mine, ["set", "1.0", "2.0", "--drifting"])
    assert result.exit_code == 0
    assert not result.exception
    assert "Set drifting mine at 1.0,2.0" in result.output


def test_mine_remove(runner):
    """Normal case: ``mine remove`` echoes the removed coordinates."""
    result = runner.invoke(mine, ["remove", "3.0", "4.0"])
    assert result.exit_code == 0
    assert not result.exception
    assert "Removed mine at 3.0,4.0" in result.output


def test_mine_no_subcommand(runner):
    """Border case: invoking ``mine`` with no subcommand shows help."""
    result = runner.invoke(mine, [])
    assert "Manages mines." in result.output


def test_mine_set_missing_args(runner):
    """Border case: ``mine set`` without coordinates produces a usage error."""
    result = runner.invoke(mine, ["set"])
    assert result.exit_code != 0
    assert result.exception is not None
