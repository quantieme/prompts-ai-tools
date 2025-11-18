import pytest
from solution import UserAuth

def test_register_valid_user():
    auth = UserAuth()
    assert auth.register_user("john_doe", "password123") == True

def test_register_duplicate_user():
    auth = UserAuth()
    auth.register_user("john", "password123")
    assert auth.register_user("john", "different456") == False

def test_register_short_password():
    auth = UserAuth()
    assert auth.register_user("john", "short") == False

def test_register_short_username():
    auth = UserAuth()
    assert auth.register_user("ab", "password123") == False

def test_register_empty_username():
    auth = UserAuth()
    assert auth.register_user("", "password123") == False

def test_login_success():
    auth = UserAuth()
    auth.register_user("john", "password123")
    assert auth.login_user("john", "password123") == True

def test_login_wrong_password():
    auth = UserAuth()
    auth.register_user("john", "password123")
    assert auth.login_user("john", "wrongpass") == False

def test_login_nonexistent_user():
    auth = UserAuth()
    assert auth.login_user("nobody", "password123") == False

def test_change_password_success():
    auth = UserAuth()
    auth.register_user("john", "oldpass123")
    assert auth.change_password("john", "oldpass123", "newpass456") == True
    assert auth.login_user("john", "newpass456") == True

def test_change_password_wrong_old():
    auth = UserAuth()
    auth.register_user("john", "oldpass123")
    assert auth.change_password("john", "wrongold", "newpass456") == False

def test_change_password_too_short():
    auth = UserAuth()
    auth.register_user("john", "oldpass123")
    assert auth.change_password("john", "oldpass123", "short") == False
