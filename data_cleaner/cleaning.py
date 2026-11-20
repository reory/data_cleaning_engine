# Core cleaning logic - data to be fixed.

import re

JUNK_VALUES = {
    "NULL",
    "SPAM",
    "TEST",
}


def remove_junk(text: str) -> str:
    """Generic sanitisation helpers used across cleaning functions."""

    if text.strip().upper() in JUNK_VALUES:
        return ""
    
    return text


def sanitise_text(text: str) -> str:
    """Remove common junk from input."""

    if not isinstance(text, str):
        return ""

    # Remove HTML tags
    text = re.sub(r"<[^>]+>", "", text)

    # Remove emoji and non-standard symbols
    text = re.sub(r"[^\w\s'\-,.@]", "", text)

    # Collapse repeated punctuation
    text = re.sub(r"[!?.]{2,}", "", text)

    return text

# Name cleaning and normalisation.
def clean_name(name: str) -> str:
    """Normalise and sanitise name input"""

    if not isinstance(name, str):
        return ""

    name = sanitise_text(name)
    name = remove_junk(name)

    name = name.strip()  # Trim outer spaces
    name = re.sub(r"\s+", " ", name)
    name = name.title()

    return name

# Email cleaning and normalisation.
def clean_email(email: str) -> str:
    """Normalise and sanitise email input"""

    if not isinstance(email, str):
        return ""

    email = email.strip().lower()

    # Remove unsupported characters.
    email = re.sub(r"[^a-z0-9@._+-]", "", email)

    # Collapse multiple @ symbols.
    email = re.sub(r"@+", "@", email)

    # Collapse repeated dots.
    email = re.sub(r"\.{2,}", ".", email)

    return email

# Phone number cleaning and normalisation.
def clean_phone(phone: str) -> str:
    """Strip non-digits and normalise phone number"""

    if not isinstance(phone, str):
        return ""

    digits = re.sub(r"\D", "", phone)
    return digits

# Address cleaning and normalisation.
def clean_address(address: str) -> str:
    """Normalise and sanitise an address string."""

    if not isinstance(address, str):
        return ""

    address = sanitise_text(address)

    
    address = address.strip()

    
    address = re.sub(r"\s*,\s*", ", ", address)

    
    address = re.sub(r",(?=\S)", ", ", address)

    
    if address.endswith(","):
        address = address + " "

    
    address = re.sub(r"\s{2,}", " ", address)

    
    address = address.title()

    
    small_words = {"Of", "The", "And", "Or"}
    parts = address.split()
    address = " ".join(word.lower() if word in small_words else word for word in parts)

    return address

# Postcode cleaning and normalisation.
def clean_postcode(postcode: str) -> str:
    """Normalise and sanitise postcode input"""

    if not isinstance(postcode, str):
        return ""


    postcode = postcode.strip().upper()

    postcode = re.sub(r"[^A-Z0-9 ]", "", postcode)

    postcode = re.sub(r"\s+", " ", postcode)

    postcode = postcode.replace(" ", "")

    if len(postcode) > 3:
        # Reinsert a space before the final three postcode characters.
        postcode = postcode[:-3] + " " + postcode[-3:]

    return postcode
