"""Unit tests for :func:`click.formatting.join_options`.

``join_options`` takes an iterable of option strings, sorts them by the
length of their prefix (as determined by ``_split_opt``), joins them with
``", "`` and returns a tuple ``(formatted_string, any_prefix_is_slash)``
where the second element is ``True`` when any option's prefix is ``/``.

These tests verify the formatted string value and the slash flag directly,
covering short/long ordering, the slash flag, single options, options of
equal prefix length and the inter-option separator.
"""

from click.formatting import join_options
from click.parser import _split_opt


def test_join_options_marks_slash_prefix() -> None:
    """The ``any_prefix_is_slash`` flag is ``True`` when at least one
    option has a ``/`` prefix, even when another option uses ``-``.

    Both ``-v`` and ``/V`` have a one-character prefix (length 1), so the
    stable sort preserves the original input order.
    """
    text, any_prefix_is_slash = join_options(["-v", "/V"])
    assert text == "-v, /V"
    assert any_prefix_is_slash is True


def test_join_options_short_and_long_order() -> None:
    """Short options (``-`` prefix, length 1) are placed before long
    options (``--`` prefix, length 2) regardless of input order.
    """
    text, any_prefix_is_slash = join_options(["--verbose", "-v"])
    assert text == "-v, --verbose"
    assert any_prefix_is_slash is False


def test_join_options_no_slash_flag_is_false() -> None:
    """When no option uses a ``/`` prefix the flag is ``False``."""
    text, any_prefix_is_slash = join_options(["-f", "--verbose"])
    assert text == "-f, --verbose"
    assert any_prefix_is_slash is False


def test_join_options_single_option() -> None:
    """A single option yields just that option's text and no separator."""
    text, any_prefix_is_slash = join_options(["--verbose"])
    assert text == "--verbose"
    assert any_prefix_is_slash is False


def test_join_options_single_slash_option() -> None:
    """A single ``/``-prefixed option sets the flag and has no separator."""
    text, any_prefix_is_slash = join_options(["/verbose"])
    assert text == "/verbose"
    assert any_prefix_is_slash is True


def test_join_options_same_prefix_length_preserves_input_order() -> None:
    """Options whose prefixes have equal length keep their original
    relative order because ``list.sort`` is stable.
    """
    text, any_prefix_is_slash = join_options(["-v", "-f"])
    assert text == "-v, -f"
    assert any_prefix_is_slash is False


def test_join_options_separator_is_comma_space() -> None:
    """The separator between joined options is exactly ``", "``."""
    text, _ = join_options(["-v", "-f", "--verbose"])
    assert text == "-v, -f, --verbose"
    assert ", " in text
    # No other separators (e.g. ``"; "``) should appear.
    assert "; " not in text


def test_join_options_long_then_short_then_slash() -> None:
    """Mixed prefixes: length-1 options (``-`` and ``/``) come before the
    length-2 ``--`` option, in their original relative order, and the
    slash flag is raised.
    """
    text, any_prefix_is_slash = join_options(["--verbose", "-v", "/V"])
    assert text == "-v, /V, --verbose"
    assert any_prefix_is_slash is True


def test_join_options_accepts_iterable() -> None:
    """``join_options`` accepts any iterable, not just a list."""
    text, any_prefix_is_slash = join_options(iter(["-v", "--verbose"]))
    assert text == "-v, --verbose"
    assert any_prefix_is_slash is False


def test_join_options_split_opt_prefix_lengths() -> None:
    """Sanity-check that ``_split_opt`` reports the prefix lengths that
    ``join_options`` relies on for its sort.
    """
    assert _split_opt("-v")[0] == "-"
    assert _split_opt("--verbose")[0] == "--"
    assert _split_opt("/V")[0] == "/"
    assert len(_split_opt("-v")[0]) == 1
    assert len(_split_opt("--verbose")[0]) == 2
    assert len(_split_opt("/V")[0]) == 1
