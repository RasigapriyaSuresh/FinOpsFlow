
import csv
from collections import Counter

files = [
    "data/sample/cloud_budget_2023/cloud_budget_2023_dataset.csv",
    "data/sample/focus/focus_sample_10000.csv"
]

for path in files:
    print("\n" + "=" * 60)
    print("FILE:", path)

    with open(path, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        missing = Counter()
        seen = set()
        total = 0
        duplicates = 0

        for row in reader:
            total += 1

            for key, value in row.items():
                if value is None or not value.strip():
                    missing[key] += 1

            row_key = tuple(row.values())

            if row_key in seen:
                duplicates += 1

            seen.add(row_key)

        print("Rows:", total)
        print("Columns:", len(reader.fieldnames))
        print("Missing values:", dict(missing))
        print("Duplicate rows:", duplicates)


import csv

path = "data/sample/focus/focus_sample_10000.csv"

with open(path, encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    missing_rows = []

    for row_number, row in enumerate(reader, start=2):
        missing_columns = [
            column for column, value in row.items()
            if value is None or not value.strip()
        ]

        if missing_columns:
            missing_rows.append((row_number, missing_columns, row))

print("Total rows containing missing values:", len(missing_rows))

for row_number, columns, row in missing_rows[:10]:
    print("\nCSV row:", row_number)
    print("Missing columns:", columns)
    print("Provider:", row.get("ProviderName"))
    print("Service:", row.get("ServiceName"))
    print("Resource:", row.get("ResourceName"))



import csv
from collections import Counter, defaultdict

path = "data/sample/focus/focus_sample_10000.csv"

provider_rows = Counter()
provider_missing = Counter()
column_by_provider = defaultdict(Counter)

with open(path, encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        provider = row.get("ProviderName", "Unknown")
        provider_rows[provider] += 1

        missing_columns = [
            column for column, value in row.items()
            if value is None or not value.strip()
        ]

        if missing_columns:
            provider_missing[provider] += 1

            for column in missing_columns:
                column_by_provider[provider][column] += 1

print("\nRECORDS BY PROVIDER")
for provider, count in provider_rows.items():
    print(provider, ":", count)

print("\nROWS WITH MISSING VALUES BY PROVIDER")
for provider, count in provider_missing.items():
    print(provider, ":", count)

print("\nMISSING COLUMNS BY PROVIDER")
for provider, columns in column_by_provider.items():
    print("\nProvider:", provider)
    for column, count in columns.items():
        print(column, ":", count)
