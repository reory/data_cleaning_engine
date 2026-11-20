from hypothesis import given
from hypothesis.strategies import text

from data_cleaner.cleaning import clean_postcode


@given(text())
def test_postcode_cleaning_idempotent(s):
    """cleaning twice should give same result"""

    assert clean_postcode(clean_postcode(s)) == clean_postcode(s)


@given(text())
def test_postcode_uppercase(s):
    """cleaned postcode should be fully uppercase"""

    cleaned = clean_postcode(s)
    assert cleaned == cleaned.upper()


@given(text())
def test_postcode_has_no_illegal_chars(s):
    """postcode must contain only letters, digits, or spaces"""

    cleaned = clean_postcode(s)
    assert all(c.isalnum() or c == " " for c in cleaned)
