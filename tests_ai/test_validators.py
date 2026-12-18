import pytest
from validators import is_valid_email, password_strength

@pytest.mark.parametrize("email", ["a@b.co", "x@y.edu"])
def test_valid_email_accepts_standard_address(email):
    assert is_valid_email(email)

@pytest.mark.parametrize("email", ["", "@b.co", "a@b", "a@@b.co", "a@test.com"])
def test_invalid_email_rejected(email):
    assert not is_valid_email(email)

def test_password_strength_classes():
    assert password_strength("short1") == "weak"
    assert password_strength("abcdefgh") == "medium"
    assert password_strength("abcdefg1") == "strong"
