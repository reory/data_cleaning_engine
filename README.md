# 🧹 Data Cleaning Engine

![Last Commit](https://img.shields.io/github/last-commit/reory/data_cleaning_engine?cacheSeconds=60)
![Repo Size](https://img.shields.io/github/repo-size/reory/data_cleaning_engine?cacheSeconds=60)
![License](https://img.shields.io/badge/License-MIT-green)

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Hypothesis](https://img.shields.io/badge/Hypothesis-5A2DFF?logo=hypothesis&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge)

A lightweight, modular, and extensible **data‑cleaning engine** built in Python.  
Designed to normalise messy real‑world CSV data — names, emails, phone numbers, addresses, and postcodes — into a consistent, predictable format.

This project focuses on **robustness**, **idempotency**, and **property‑based testing** using Hypothesis.  
It is intentionally small, readable, and easy to extend in future versions.

---

## 📖 Table of Contents

- [Why I built This](#-why-i-built-this)
- [Example Cleaning Engine In Action](#-example-cleaning-engine-in-action)
- [Validation Report](#-validation-report)
- [Features](#-features)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Running The Cleaner](#-running-the-cleaner)
- [Generate A Hell Dataset](#-generating-a-hell-dataset-for-stress-testing)
- [Running Tests](#run-the-full-test-suite)
- [Roadmap Features](#️-roadmap-features)

---

## 💡 Why I Built This

I built this project to create a reusable data cleaning engine that standardises inconsistent input and improves data quality before further processing.

Along the way, I explored property-based testing, idempotent transformations, and maintainable Python design.

---

## 🧪 Example Cleaning Engine In Action

### Before

```csv
mario!!,mario@nintendo,123-456-7890,1 mushroom kingdom,MK1 1UP
o'malley,omalley@gmail,0044 12 12 12 12,4 st patricks rd,D02X285
jane doe,jane.doe@example.com,07700 900111,10 downing street,SW1A 2AA
```

### After

```csv
Mario,mario@nintendo,1234567890,1 Mushroom Kingdom,MK1 1UP
O'Malley,omalley@gmail,004412121212,4 St Patricks Rd,D02X 285
Jane Doe,jane.doe@example.com,07700900111,10 Downing Street,SW1A 2AA
```

---

## 📊 Validation Report

The engine reports how many cleaned records still fail validation checks.

```text
Rows Processed: 47
Invalid Emails: 43
Invalid Phones: 32
Invalid Addresses: 37
Invalid Postcodes: 41
```

This provides a quick overview of overall dataset quality after cleaning.

---

## ✨ Features

- Normalises:
  - Names (spacing, casing, sanitisation)
  - Emails (lowercasing, trimming)
  - Phone numbers (digit extraction)
  - Addresses (spacing, punctuation, casing)
  - Postcodes (spacing, casing)

- Sanitises:
  - HTML tags
  - Emoji and unsupported characters
  - Excess punctuation
  - Known junk values (`NULL`, `SPAM`, `TEST`)

- Fully tested with Hypothesis for property‑based coverage

- Includes a hell dataset generator for stress‑testing

---

## 📦 Project Structure

```plaintext
data_cleaning_engine/
│
├── data_cleaner/
│   ├── __init__.py
│   ├── cleaning.py          # Cleaning and sanitisation logic
│   └── validators.py        # Validation rules and checks
│
├── tests/
│   ├── test_clean_address.py   # Address cleaning tests
│   ├── test_clean_email.py     # Email cleaning tests
│   ├── test_clean_name.py      # Name cleaning tests
│   ├── test_clean_phone.py     # Phone cleaning tests
│   ├── test_clean_postcode.py  # Postcode cleaning tests
│   └── test_validators.py      # Validator tests
│
├── generate_csv.py         # Generates chaotic CSV datasets
├── run_cleaning_demo.py    # Runs cleaning and validation demo
├── pyproject.toml          # Project configuration and dependencies
├── README.md              # Project documentation
└── CONTRIBUTING.md        # Contribution guide
```

---

## 🚀 Installation

### Clone the repository:

```bash
git clone https://github.com/reory/data_cleaning_engine.git
cd data_cleaning_engine
```

### Create a virtual environment:

```bash
uv venv .venv
```

### Activate it:

```bash
**Windows PowerShell**
.venv/Scripts/activate.ps1
```

## Install dependencies:

```bash
uv sync
```

---

## 🧼 Running the Cleaner

> **Note**
>
> The demo script uses a hard-coded input file (`sample_data.csv`).
> Rename your CSV accordingly or update the `input_file` variable in `run_cleaning_demo.py`.

To clean a CSV file:

- Place your input file in the project root (e.g., `sample_data.csv`)
- Run the demo script:
```bash
python run_cleaning_demo.py
```

- This will produce:

- cleaned_output.csv

---

## 🔥 Generating a Hell Dataset (for Stress Testing)

This project includes a generator that produces **1,000 rows of chaotic, corrupted, line-break-infected corporate data**.

Run:

```bash
python generate_csv.py
```

This will create:

```text
hell_dataset.csv
```

Every run produces a **different** dataset.

> **Note**
>
> To run the cleaner against the generated dataset, rename
> `hell_dataset.csv` to `sample_data.csv`, or update the
> `input_file` variable in `run_cleaning_demo.py`.
>
> The cleaned dataset will be written to `cleaned_output.csv`
> along with a validation report summary.

---

## 🧪 Running Tests

This project uses **Hypothesis** for property‑based testing.

### Run the full test suite:

```bash
pytest -q
```

- Hypothesis automatically generates thousands of random inputs to validate:

- idempotency  
- stability  
- Unicode handling  
- whitespace normalisation  
- email/phone/address invariants  

---

## 🛣️ Roadmap Features

- [x] Email sanitiser (illegal character removal, multi‑@ collapse)
- [x] Address sanitiser (HTML stripping, emoji removal)
- [x] Name sanitiser (punctuation cleanup, HTML removal)
- [x] Validation report (flag suspicious records)
- [ ] CLI tool (`clean-csv input.csv output.csv`)
- [ ] Streamlit/React UI for drag‑and‑drop cleaning

---

* **Built by Roy Peters** 😁
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Roy%20Peters-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/roy-p-74980b382/)