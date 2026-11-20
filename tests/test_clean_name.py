from hypothesis import given
from hypothesis.strategies import text

from data_cleaner.cleaning import clean_name


@given(text())
def test_cleaning_is_idempotent(s):
    """Cleaning twice should return the same result"""

    assert clean_name(clean_name(s)) == clean_name(s)


@given(text())
def test_no_loading_or_trailing_spaces(s):
    """Cleaned name should have no outer spaces"""

    cleaned = clean_name(s)
    assert cleaned == cleaned.strip()


@given(text())
def test_no_double_spaces(s):
    """Cleaned name should not contain consecutive spaces"""

    cleaned = clean_name(s)
    assert "  " not in cleaned


def test_removes_html_tags():
    """Ensure HTML tags are removed from names."""

    assert clean_name("<b>Mario</b>") == "Mario"


def test_removes_excess_punctuation():
    """Ensure excess punctuation is removed from names."""

    assert clean_name("mario!!") == "Mario"


def test_removes_junk_values():
    """Ensure known junk values are removed."""

    assert clean_name("NULL") == ""
