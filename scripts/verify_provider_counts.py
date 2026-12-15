
import csv
from collections import Counter
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATASET_PATH = (
    PROJECT_ROOT
    / "data"
    / "sample"
    / "cloud_budget_2023"
    / "cloud_budget_2023_dataset.csv"
)

counts = Counter()

with DATASET_PATH.open(
    "r",
    encoding="utf-8-sig",
    newline=""
) as file:
    reader = csv.DictReader(file)

    for row in reader:
        provider = (row.get("cloud_provider") or "").strip()
        counts[provider] += 1

print("INDEPENDENT PROVIDER COUNT")
print("--------------------------")

for provider, count in sorted(counts.items()):
    print(f"{provider}: {count}")

print(f"\nTotal records: {sum(counts.values())}")
