# Contributing to the Data Cleaning Engine

Thanks for your interest in contributing.

This project focuses on cleaning, sanitising, and validating messy CSV data using small, readable, and easily testable Python functions.

## 🧱 Project Philosophy

- Keep the code simple and readable
- Prefer pure functions and idempotent transformations
- Avoid unnecessary dependencies
- Favour small, focused changes
- Ensure cleaning behaviour is predictable
- Maintain Hypothesis coverage where appropriate

## 🏗️ Development Setup

Clone the repository:

```bash
git clone https://github.com/reory/data-cleaning-engine.git
cd data_cleaning_engine
```

### Create a virtual environment:

```bash
uv venv .venv
```

### Activate it:

```bash
.venv/Scripts/activate.ps1
```

Install dependencies:

```bash
uv sync
```

## 🧪 Running Tests

Run the full test suite:

```bash
pytest -q
```

This project uses Hypothesis for property-based testing to validate cleaning and validation behaviour across a wide range of inputs.

## 📁 Project Structure

```plaintext
data_cleaner/
├── cleaning.py      # Cleaning and sanitisation logic
├── validators.py    # Validation rules

tests/
├── test_clean_address.py
├── test_clean_email.py
├── test_clean_name.py
├── test_clean_phone.py
├── test_clean_postcode.py
└── test_validators.py

generate_csv.py      # Chaos dataset generator
run_cleaning_demo.py # Cleaning and validation demo
```

## ✨ Adding New Features

When adding new cleaning or validation logic:

1. Keep functions small and focused
2. Preserve existing behaviour where possible
3. Ensure transformations remain idempotent
4. Add or update tests
5. Update the README if user-facing behaviour changes

## 🔀 Pull Requests

Please ensure your pull request includes:

- A clear description of the change
- Relevant test coverage
- No unrelated formatting changes
- No unnecessary dependencies
- No large refactors unless discussed first

Small, focused contributions are preferred.

## 🙌 Thanks

Contributions that improve cleaning accuracy, validation quality, testing, documentation, or developer experience are always welcome.