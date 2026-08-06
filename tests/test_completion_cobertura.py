import importlib.util
from pathlib import Path

from click.shell_completion import CompletionItem

# The completion example lives under examples/completion/ which is not a
# Python package (no __init__.py), so load it directly from its file path.
_module_path = (
    Path(__file__).resolve().parent.parent / "examples" / "completion" / "completion.py"
)
_spec = importlib.util.spec_from_file_location("completion", _module_path)
assert _spec is not None and _spec.loader is not None
_completion_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_completion_module)
list_users = _completion_module.list_users


def test_list_users():
    """Caso normal: incomplete que coincide con un nombre de usuario."""
    result = list_users(None, None, "bob")
    assert len(result) == 1
    assert isinstance(result[0], CompletionItem)
    assert result[0].value == "bob"
    assert result[0].help == "butcher"


def test_list_users_match_on_help():
    """Caso normal: incomplete que coincide con la descripcion (help)."""
    result = list_users(None, None, "baker")
    assert len(result) == 1
    assert isinstance(result[0], CompletionItem)
    assert result[0].value == "alice"
    assert result[0].help == "baker"


def test_list_users_empty_input():
    """Caso borde: incomplete vacio coincide con todos los usuarios."""
    result = list_users(None, None, "")
    assert len(result) == 3
    values = [item.value for item in result]
    assert values == ["bob", "alice", "jerry"]
    assert all(isinstance(item, CompletionItem) for item in result)


def test_list_users_no_match():
    """Caso borde: incomplete que no coincide con ningun usuario ni help."""
    result = list_users(None, None, "zzz")
    assert result == []


def test_list_users_partial_help():
    """Caso normal: incomplete parcial que coincide con ayuda compuesta."""
    result = list_users(None, None, "candlestick")
    assert len(result) == 1
    assert result[0].value == "jerry"
    assert result[0].help == "candlestick maker"
