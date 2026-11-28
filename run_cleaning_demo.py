# run the file: python run_cleaning_demo.py

import csv

from data_cleaner.cleaning import (
    clean_address,
    clean_email,
    clean_name,
    clean_phone,
    clean_postcode,
)
from data_cleaner.validators import (
    is_valid_address,
    is_valid_email,
    is_valid_name,
    is_valid_phone,
    is_valid_postcode,
)

# Counters
invalid_emails = 0
invalid_phones = 0
invalid_addresses = 0
invalid_postcodes = 0
invalid_names = 0
# Row counter
rows_processed = 0

input_file = "sample_data.csv"
output_file = "cleaned_output.csv"

with open(input_file, newline="", encoding="utf-8") as infile, open(
    output_file, "w", newline="", encoding="utf-8"
) as outfile:

    reader = csv.DictReader(infile)
    fieldnames = reader.fieldnames

    if fieldnames is None:
        raise ValueError("CSV file is missing a header row")

    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()

    # Iterate through each input row
    for row in reader:
        rows_processed += 1
        
        cleaned = {
            "name": clean_name(row["name"]),
            "email": clean_email(row["email"]),
            "phone": clean_phone(row["phone"]),
            "address": clean_address(row["address"]),
            "postcode": clean_postcode(row["postcode"]),
        }

        if not is_valid_name(cleaned["name"]):
            invalid_names += 1

        if not is_valid_email(cleaned["email"]):
            invalid_emails += 1

        if not is_valid_phone(cleaned["phone"]):
            invalid_phones += 1

        if not is_valid_address(cleaned["address"]):
            invalid_addresses += 1

        if not is_valid_postcode(cleaned["postcode"]):
            invalid_postcodes += 1

        writer.writerow(cleaned)

print("✅ Cleaning completed successfully. Output saved to cleaned_output.csv")

print("\nValidation Report")
print("-" * 20)
print(f"Rows Processed: {rows_processed}")
print(f"Invalid Names: {invalid_names}")
print(f"Invalid Emails: {invalid_emails}")
print(f"Invalid Phones: {invalid_phones}")
print(f"Invalid Addresses: {invalid_addresses}")
print(f"Invalid Postcodes: {invalid_postcodes}")
