import pytest

from profile_validator import is_notified


@pytest.mark.parametrize(
    ("user", "expected"),
    [
        ({"id": 1, "username": "amina", "settings": {"notifications": True}}, True),
        ({"id": 2, "username": "brian"}, False),
        ({"id": 3, "username": "chebet", "settings": {}}, False),
        ({"id": 4, "username": "dina", "settings": None}, False),
        ({"id": 5, "username": "dina2", "settings": {"notifications": False}}, False),
    ],
    ids=[
        "notifications-on",
        "settings-missing",
        "notifications-missing",
        "settings-null",
        "notifications-off",
    ],
)
def test_is_notified_handles_profile_settings(user, expected):
    assert is_notified(user) is expected
