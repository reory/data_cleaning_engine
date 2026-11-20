import re

FAKE_PHONES = {
    "0000000000",
    "1111111111",
    "1234567890",
    "0123456789",
}


def is_valid_email(email: str) -> bool:
    """Check email meets basic validity rules"""

    if not isinstance(email, str):
        return False  # guard -> non:string -> invalid

    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email.strip()) is not None


def is_valid_phone(phone: str) -> bool:
    """Check phone meets basic validity rules"""

    if not isinstance(phone, str):
        return False

    digits = re.sub(r"\D", "", phone)

    if not (7 <= len(digits) <= 15):
        return False

    # Reject numbers made up of a single repeated digit.
    if len(set(digits)) == 1:
        return False

    # Reject common placeholder values.
    return digits not in FAKE_PHONES


def is_valid_name(name: str) -> bool:
    """Check name meets basic validity rules"""

    if not isinstance(name, str):
        return False

    return len(name.strip()) > 0


def is_valid_postcode(postcode: str) -> bool:
    """Check postcode meets basic validity rules"""

    if not isinstance(postcode, str):
        return False

    postcode = postcode.strip().upper()
    pattern = r"^[A-Z]{1,2}\d[A-Z\d]?\s*\d[A-Z]{2}$"

    return re.match(pattern, postcode) is not None


def is_valid_address(address: str) -> bool:
    """Check address meets basic validity rules"""

    if not isinstance(address, str):
        return False

    address = address.strip()

    # Basic length check
    if len(address) < 5:
        return False

    if not re.search(r"[A-Za-z]", address):
        return False

    return bool(re.search(r"\d", address))
