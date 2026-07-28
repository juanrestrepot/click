from __future__ import annotations

import sys

import pytest

from click.utils import make_str


def test_make_str_decodes_bytes_without_raising(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """make_str decodes bytes using the filesystem encoding and falls back
    to utf-8 with 'replace' on UnicodeError, never raising an exception.

    This exercises the BYTES branch of make_str, which today is not covered
    by any other test and would only be discovered on a machine with a
    different locale.
    """
    # ASCII bytes decode directly via the filesystem encoding path.
    assert make_str(b"hello") == "hello"

    # Force a filesystem encoding that cannot decode non-ASCII bytes,
    # triggering the UnicodeError fallback to utf-8 with 'replace'.
    monkeypatch.setattr(sys, "getfilesystemencoding", lambda: "ascii")
    assert make_str(b"\xc3\xa9") == "\u00e9"  # 'é' encoded in utf-8

    # Bytes that are invalid in both the filesystem encoding and utf-8
    # are replaced with U+FFFD, not raised.
    assert make_str(b"\x80abc") == "\ufffdabc"


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("hello", "hello"),
        ("", ""),
        ("café", "café"),
    ],
)
def test_make_str_takes_str_as_is(value: str, expected: str) -> None:
    """A str is returned as-is (str() is identity for str)."""
    assert make_str(value) == expected


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (b"hello", "hello"),
        (b"", ""),
        (b"123", "123"),
    ],
)
def test_make_str_decodes_bytes(value: bytes, expected: str) -> None:
    """ASCII bytes are decoded using the filesystem encoding."""
    assert make_str(value) == expected


def test_make_str_handles_none() -> None:
    """None is converted via str() to the string 'None', not to an empty
    string.

    NOTE: This appears to be a latent bug. The ``echo`` function treats
    ``None`` as an empty string, but ``make_str(None)`` returns ``'None'``
    because it falls through to ``str(None)``. The expected behaviour might
    be ``''`` for consistency, but we assert the ACTUAL behaviour without
    modifying the source code.
    """
    assert make_str(None) == "None"


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (123, "123"),
        (3.14, "3.14"),
        ([1, 2], "[1, 2]"),
        ({"a": 1}, "{'a': 1}"),
        (True, "True"),
    ],
)
def test_make_str_converts_other_objects(value: object, expected: str) -> None:
    """Non-bytes objects are converted with str()."""
    assert make_str(value) == expected
