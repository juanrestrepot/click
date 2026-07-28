from click.formatting import iter_rows


def test_iter_rows_pads_short_rows():
    """``iter_rows`` normalises every row to ``col_count`` columns.

    Covers:
        (a) a row already at ``col_count`` passes through intact;
        (b) a shorter row is padded up to ``col_count``;
        (c) the padding value is the empty string ``""``;
        (d) ``col_count`` larger than every input row is handled.
    """
    # (a) Already-complete row passes intact.
    assert list(iter_rows([("a", "b")], 2)) == [("a", "b")]

    # (b)+(c) A single-element row padded to 2 columns uses "" as filler.
    assert list(iter_rows([("a",)], 2)) == [("a", "")]

    # (d) col_count larger than any row: "x" -> ("x", "", "").
    assert list(iter_rows([("x",)], 3)) == [("x", "", "")]

    # Mixed input: a complete row followed by a short row.
    assert list(iter_rows([("a", "b"), ("c",)], 2)) == [
        ("a", "b"),
        ("c", ""),
    ]


def test_iter_rows_empty_input():
    """An empty iterable yields no rows, regardless of ``col_count``."""
    assert list(iter_rows([], 3)) == []
