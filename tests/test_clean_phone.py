from hypothesis import given
from hypothesis.strategies import text

from data_cleaner.cleaning import clean_phone


@given(text())
def test_phone_contains_only_digits(s):
    """Ensure cleaned phone keeps only digits"""

    cleaned = clean_phone(s)
    assert (
        cleaned.isdigit() or cleaned == ""
    )  # allow empty if nothing valid remains
