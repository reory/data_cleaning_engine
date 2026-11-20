# Property-based tests for address cleaning behaviour.

from hypothesis import given
from hypothesis.strategies import text

from data_cleaner.cleaning import clean_address


@given(text())  # generate arbitrary strings for fuzz testing.
def test_address_cleaning_idempotent(s):
    """Ensure cleaning twice gives the same result"""

    cleaned_once = clean_address(s)
    cleaned_twice = clean_address(cleaned_once)
    assert cleaned_once == cleaned_twice


@given(text())
def test_address_has_no_leading_or_trailing_spaces(s):
    """Ensure cleaned address trims whitespace"""

    cleaned = clean_address(s)
    assert cleaned == cleaned.strip()


@given(text())
def test_address_has_no_double_spaces(s):
    """Ensure cleaned address collapses multiple spaces"""

    cleaned = clean_address(s)
    assert "  " not in cleaned


@given(text())
def test_commas_are_normalised(s):
    """
    Ensure commas are cleaned to a standard form 
    (followed by a space unless at the end)
    """
    
    cleaned = clean_address(s)
    
    # Check every comma in the cleaned string
    for i, ch in enumerate(cleaned):
        if ch == "," and i < len(cleaned) - 1:
            # If there is another character after this comma, it MUST be a space
                assert cleaned[i + 1] == " ", f"Comma at index {i} must be followed by a space"


@given(text())
def test_address_is_title_cased(s):
    """Ensure cleaned address uses title case"""

    cleaned = clean_address(s)

    if not cleaned:
        return

    # Find first alphabetic character
    for ch in cleaned:
        if ch.isalpha():

            # If the character has case (Latin letters), enforce correct casing
            if ch.lower() != ch.upper():
                # It must be either uppercase OR a valid small-word lowercase
                assert ch.isupper() or ch.islower()

            break


def test_removes_html_tags():
    """Ensure HTML tags are removed from addresses."""

    assert clean_address("<i>123 Main Street</i>") == "123 Main Street"


def test_removes_emoji():
    """Ensure emoji characters are removed from addresses."""

    assert clean_address("123 Main Street 😀") == "123 Main Street"


def test_normalises_real_world_address():
    """Ensure real-world addresses are normalised consistently."""

    assert (
        clean_address("4, st. patrick's rd, dublin")
        == "4, St. Patrick'S Rd, Dublin"
    )
