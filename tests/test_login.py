
from login import validate_login


def test_valid_login():
    assert validate_login("admin", "admin123") == True


def test_invalid_username():
    assert validate_login("john", "admin123") == False


def test_invalid_password():
    assert validate_login("admin", "wrong123") == False


def test_empty_username():
    assert validate_login("", "admin123") == False


def test_empty_password():
    assert validate_login("admin", "") == False
