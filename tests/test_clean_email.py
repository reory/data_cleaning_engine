from hypothesis import given
from hypothesis.strategies import text

from data_cleaner.cleaning import clean_email


@given(text())
def test_email_lowercase(s):
    """Ensure cleaned email is fully lowercase"""

    assert clean_email(s).lower() == clean_email(s)


def test_collapses_multiple_at_symbols():
    """Ensure multiple @ symbols are collapsed."""

    assert clean_email("john@@gmail.com") == "john@gmail.com"


def test_collapses_multiple_dots():
    """Ensure repeated dots are collapsed."""

    assert clean_email("john@example..com") == "john@example.com"


def test_removes_invalid_characters():
    """Ensure unsupported characters are removed."""

    assert clean_email("john😀@gmail.com") == "john@gmail.com"


def test_trims_whitespace():
    """Ensure leading and trailing whitespace is removed."""

    assert clean_email("  john@gmail.com  ") == "john@gmail.com"

