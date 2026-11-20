# Property‑based tests for all data validators, ensuring they return booleans,
# behave consistently, and remain stable under repeated evaluation.

from hypothesis import given
from hypothesis.strategies import text

from data_cleaner.validators import (
    is_valid_address,
    is_valid_email,
    is_valid_name,
    is_valid_phone,
    is_valid_postcode,
)


@given(text())
def test_email_validator_returns_bool(s):
    """validator should always return a bool"""

    assert isinstance(is_valid_email(s), bool)


@given(text())
def test_email_validator_idempotent(s):
    """calling twice should give same result"""

    assert is_valid_email(s) == is_valid_email(s)


@given(text())
def test_phone_validator_returns_bool(s):
    """validator should always return a bool"""

    assert isinstance(is_valid_phone(s), bool)


@given(text())
def test_phone_validator_idempotent(s):
    """calling twice should give same result"""

    assert is_valid_phone(s) == is_valid_phone(s)


@given(text())
def test_name_validator_returns_bool(s):
    """validator should always return a bool"""

    assert isinstance(is_valid_name(s), bool)


@given(text())
def test_name_validator_idempotent(s):
    """calling twice should give same result"""

    assert is_valid_name(s) == is_valid_name(s)


@given(text())
def test_address_validator_returns_bool(s):
    """validator should always return a bool"""

    assert isinstance(is_valid_address(s), bool)


@given(text())
def test_address_validator_idempotent(s):
    """calling twice should give same result"""

    assert is_valid_address(s) == is_valid_address(s)


@given(text())
def test_postcode_validator_returns_bool(s):
    """validator should always return a bool"""

    assert isinstance(is_valid_postcode(s), bool)


@given(text())
def test_postcode_validator_idempotent(s):
    """Validator should behave consistently"""

    assert is_valid_postcode(s) == is_valid_postcode(s)


def test_phone_validator_rejects_repeated_digits():
    """Validator should reject repeated-digit phone numbers."""

    assert not is_valid_phone("0000000000")


def test_phone_validator_rejects_placeholder_number():
    """Validator should reject common placeholder phone numbers."""

    assert not is_valid_phone("1234567890")


def test_phone_validator_accepts_valid_number():
    """Validator should accept valid phone numbers."""

    assert is_valid_phone("07700 900123")


def test_email_validator_accepts_valid_email():
    """Validator should accept valid email addresses."""

    assert is_valid_email("john@example.com")


def test_email_validator_rejects_invalid_email():
    """Validator should reject invalid email addresses."""

    assert not is_valid_email("john@example")
