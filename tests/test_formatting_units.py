"""Direct unit tests for :func:`click.formatting.measure_table`.

These tests call ``measure_table`` by name (not indirectly through the
CLI runner) so that a change in its behaviour is caught immediately and
with a clear error message.
"""

from click.formatting import measure_table


def test_measure_table_widths_per_column():
    """``measure_table`` returns the maximum visible width per column.

    Covers:
      (a) two-column rows with varying widths,
      (b) a single row,
      (c) an empty list,
      (d) rows where the second column is the longest,
      (e) the return value is always a ``tuple``.
    """
    # (a) Two-column rows: max width per column.
    rows = [("a", "b"), ("longer", "c")]
    result = measure_table(rows)
    assert result == (6, 1)
    assert isinstance(result, tuple)

    # (b) Single row.
    rows = [("a", "b")]
    result = measure_table(rows)
    assert result == (1, 1)
    assert isinstance(result, tuple)

    # (c) Empty list.
    rows: list[tuple[str, str]] = []
    result = measure_table(rows)
    assert result == ()
    assert isinstance(result, tuple)

    # (d) Second column is the longest.
    rows = [("corta", "mucho mas larga"), ("a", "b")]
    result = measure_table(rows)
    assert result == (5, 15)
    assert isinstance(result, tuple)


def test_measure_table_single_column_row():
    """A row with a single column yields a one-element tuple."""
    result = measure_table([("solo",)])
    assert result == (4,)
    assert isinstance(result, tuple)


def test_measure_table_three_columns():
    """Three-column rows measure each column independently."""
    result = measure_table([("a", "bb", "ccc"), ("dddd", "e", "f")])
    assert result == (4, 2, 3)
    assert isinstance(result, tuple)


def test_measure_table_ansi_is_zero_width():
    """ANSI escape sequences do not count toward column width."""
    # "\x1b[31m" + "hi" + "\x1b[0m" → visible width 2
    styled = "\x1b[31mhi\x1b[0m"
    result = measure_table([(styled, "x")])
    assert result == (2, 1)
    assert isinstance(result, tuple)
