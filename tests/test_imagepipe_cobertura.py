"""Tests for the ``copy_filename`` function in the imagepipe example.

The imagepipe example module imports :mod:`PIL` (pillow) at import time, but
the project's test suite does not depend on pillow.  We inject lightweight
stand-in modules into ``sys.modules`` so that ``imagepipe`` can be imported
even when pillow is absent.  ``copy_filename`` itself never touches PIL, so
the fakes are only needed to satisfy the module-level imports.
"""

from __future__ import annotations

import os
import sys
import types

# ---------------------------------------------------------------------------
# Make ``examples/imagepipe`` importable as the ``imagepipe`` package.
# ---------------------------------------------------------------------------
_IMAGEPIPE_DIR = os.path.join(os.path.dirname(__file__), "..", "examples", "imagepipe")
_IMAGEPIPE_DIR = os.path.abspath(_IMAGEPIPE_DIR)
if _IMAGEPIPE_DIR not in sys.path:
    sys.path.insert(0, _IMAGEPIPE_DIR)

# ---------------------------------------------------------------------------
# Inject minimal fake PIL modules so that importing imagepipe.py works
# even when pillow is not installed.  If pillow *is* installed we leave the
# real modules untouched.
# ---------------------------------------------------------------------------
for _name in ("PIL", "PIL.Image", "PIL.ImageEnhance", "PIL.ImageFilter"):
    if _name not in sys.modules:
        sys.modules[_name] = types.ModuleType(_name)

_PIL = sys.modules["PIL"]
_PIL.Image = sys.modules["PIL.Image"]
_PIL.ImageEnhance = sys.modules["PIL.ImageEnhance"]
_PIL.ImageFilter = sys.modules["PIL.ImageFilter"]

from imagepipe import copy_filename  # noqa: E402


class FakeImage:
    """Minimal stand-in for a PIL ``Image`` object.

    ``copy_filename`` only reads and writes the ``filename`` attribute, so a
    plain object with that attribute is sufficient to exercise it.
    """

    def __init__(self, filename: str | None = None) -> None:
        self.filename = filename


def test_copy_filename() -> None:
    """The normal case: copy_filename assigns old's filename to new and
    returns the *new* object (not a copy).
    """
    new = FakeImage("new.png")
    old = FakeImage("original.jpg")
    result = copy_filename(new, old)

    assert result is new
    assert new.filename == "original.jpg"
    # old is left unchanged
    assert old.filename == "original.jpg"


def test_copy_filename_empty_filename() -> None:
    """Edge case: old.filename is an empty string.

    An empty filename is a valid boundary value — copy_filename should
    propagate it faithfully rather than skipping the assignment.
    """
    new = FakeImage("new.png")
    old = FakeImage("")
    result = copy_filename(new, old)

    assert result is new
    assert new.filename == ""


def test_copy_filename_none_filename() -> None:
    """Edge case: old.filename is ``None``.

    ``None`` is what a freshly-created PIL image has before a filename is
    assigned.  copy_filename should still copy it through.
    """
    new = FakeImage("new.png")
    old = FakeImage(None)
    result = copy_filename(new, old)

    assert result is new
    assert new.filename is None
