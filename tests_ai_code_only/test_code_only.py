from validators import is_valid_email, password_strength

def test_no_at_rejected():
    assert is_valid_email("invalid-address") is False

def test_test_domain_rejected():
    assert is_valid_email("a@test.com") is False

def test_strong_password():
    assert password_strength("abcdefg1") == "strong"
