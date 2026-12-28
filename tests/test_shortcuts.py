import pytest

from ui.shortcuts import is_send_shortcut


@pytest.mark.parametrize(
    ("key", "meta", "ctrl", "expected"),
    [
        ("Enter", True, False, True),
        ("Enter", False, True, True),
        ("Numpad Enter", True, False, True),
        ("Enter", False, False, False),
        ("S", True, False, False),
    ],
)
def test_only_enter_with_a_modifier_sends(
    key: str,
    meta: bool,
    ctrl: bool,
    expected: bool,
) -> None:
    assert is_send_shortcut(key, meta, ctrl) is expected
