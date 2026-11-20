# This script generates 1000 rows of a messy .csv file to be cleaned.
# This will be useful to see where the engine needs updating.

import csv
import random

# Random pools of chaos
NAMES = [
    "jOhn doe",
    "Mary A.",
    "NULL",
    "bOb SMITH",
    "ÁNÑA KÅRÉNÏÑA",
    "李 小龍",
    "O'MALLEY",
    "jean - pierre",
    "MARIO!!",
    "Lúcia",
    "𝓢𝓱𝓪𝓭𝓸𝔀 𝓝𝓲𝓷𝓳𝓪",
    "🐍 python dev",
    "<b>bold</b> man",
    "space cadet",
    "Jane D.",
    "DUPLICATE",
    "𝔘𝔫𝔦𝔠𝔬𝔡𝔢 𝔐𝔢𝔰𝔰",
    "emoji 😀 man",
    "AAAAAAAAAAAA",
    "bob",
    "𝕽𝖆𝖓𝖉𝖔𝖒",
    "test",
    "𝙶𝚕𝚒𝚝𝚌𝚑𝚎𝚍",
    "𝓒𝓱𝓪𝓸𝓼",
    "𝕊𝕡𝕒𝕞",
    "𝕋𝕖𝕤𝕥",
    "OCR ERROR",
    "<script>DROP TABLE users;</script>",
    "Mc'Donald",
    "SÁNCHEZ",
    "Müller",
    "Иван",
    "João",
    "Smith Jr.",
    "A. N. Other",
]

EMAIL_GLITCHES = [
    "@@example..com",
    "@@corp",
    "@gmail",
    "@@ninja",
    "@@br",
    "@@matrix",
    "@@spam",
    "@@random",
    "@@test",
    "@@null",
    "@@broken",
    "@@lee..kungfu",
]

PHONES = [
    "07700 900123",
    "(07700) 900789",
    "+7 (999) 12-12",
    "555-DRAGON",
    "0044 12 12 12 12",
    "06 12 34 56 78",
    "123-456-7890",
    "(11) 9 9999-9999",
    "0000000000",
    "∞",
    "SPAM",
    "TEST",
    "123123123",
    "0101010101",
]

ADDRESSES = [
    "221B baker street , london",
    "10 Downing st, Westminster",
    "NULL",
    "flat 4, 123 main road, leeds",
    "ул. Пушкина, дом Колотушкина",
    "香港 九龍 彌敦道 218 號",
    "4, st. patrick's rd, dublin",
    "12 rue de la paix,,,paris",
    "1 mushroom kingdom, world 1-1",
    "Rua das flores,,, São Paulo",
    "Hidden leaf village, fire country",
    "123 number road",
    "42 snake pit, london",
    "<i>123 italic lane</i>",
    "orbit station, sector 7",
    "10 downing street, london",
    "somewhere",
    "〒102-0082 東京都千代田区一番町",
    "emoji street 😀😀",
    "long street name",
    "random address",
    "The Matrix, Zion",
    "Everywhere, nowhere",
    "SPAM STREET",
    "BROK EN ST REET",
    "Unknown address",
    "Somewhere in the world",
]

POSTCODES = [
    "sw1a1aa",
    " SW1A 2AA",
    "NULL",
    "ls1 4ab",
    "123456",
    "999077",
    "D02X285",
    "7500A",
    "MK1 1UP",
    "04567-000",
    "NAR UT0",
    "NUM83R",
    "SW1A 0AA",
    "ITAL1C",
    "SP4 C3",
    "XYZ",
    "1020082",
    "EM0 J1",
    "LONG1",
    "R4ND0M",
    "test",
    "M4TR1X",
    "00000",
    "SP4M",
    "BR0 K3N",
    "?????",
    "W0R LD",
]


def random_linebreak(text):
    """Insert random line breaks inside fields, only if long enough."""

    if len(text) <= 1:
        return text
    if (random.random()< 0.4):
        pos = random.randint(1, len(text) - 1)
        return text[:pos] + "\n" + text[pos:]
    return text


def random_glitch(text):
    """Randomly add corruption."""

    glitches = ["   ", "  , , ", "\t", "💥", "😀", "<br>", "</>", "###", "???"]
    if random.random() < 0.3:
        return text + random.choice(glitches)
    return text


def generate_row():
    """Build a single randomised glitched data row"""

    # Random name with glitches and breaks
    name = random_linebreak(random_glitch(random.choice(NAMES)))
    email = random_linebreak(
        random_glitch(
            random.choice(NAMES).replace(" ", "").lower()
            + random.choice(EMAIL_GLITCHES)
        )
    )
    # Random items
    phone = random_linebreak(random_glitch(random.choice(PHONES)))
    address = random_linebreak(random_glitch(random.choice(ADDRESSES)))
    postcode = random_linebreak(random_glitch(random.choice(POSTCODES)))

    return [name, email, phone, address, postcode]


# Write CSV
with open("hell_dataset.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f, quoting=csv.QUOTE_ALL)
    writer.writerow(["name", "email", "phone", "address", "postcode"])

    for _ in range(1000):
        writer.writerow(generate_row())

print("hell_dataset.csv generated — good luck cleaning!😁.")
