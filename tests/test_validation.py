import pytest
from src.validation import validate_users


@pytest.fixture
def valid_user():
    user = {
        "id": 1,
        "name": "Test User",
        "email": "test@gmail.com"
    }
    return user


def test_valid_user(valid_user):
    status, message = validate_users(valid_user)
    assert status is True
    assert message is None

@pytest.mark.parametrize("user, expected_message", [
    (
        {
    "id": 0,
    "name": "Test User",
    "email": "test@gmail.com"
    },
    "id must be positive"
    ),
    (
        {
    "id": 1,
    "name": "",
    "email": "test@gmail.com"
    },
    "name cannot be empty"
    ),
    (
        {
    "id": 1,
    "name": "Test User",
    "email": ""
    },
    "email cannot be empty"
    ),
    (
        {
    "id": 1,
    "name": "Test User",
    "email": "testgmail.com"
    },
    "Invalid email format"
    )
    ])

def test_invalid_user(user, expected_message):
    status, message = validate_users(user)

    assert status is False
    assert message == expected_message 
