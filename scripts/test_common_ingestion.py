
import sys
from pathlib import Path

# Add the project root to Python's module search path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from ingestion.common import read_csv, profile_records


DATASET_PATH = (
    PROJECT_ROOT
    / "data"
    / "sample"
    / "cloud_budget_2023"
    / "cloud_budget_2023_dataset.csv"
)


def main():
    print("Starting Cloud Budget dataset ingestion test...")

    columns, records = read_csv(DATASET_PATH)
    profile = profile_records(columns, records)

    print("\nINGESTION RESULTS")
    print("-----------------")
    print(f"Dataset: {DATASET_PATH.name}")
    print(f"Total rows: {profile['total_rows']}")
    print(f"Total columns: {profile['total_columns']}")
    print(f"Missing values: {profile['missing_values']}")

    print("\nFIRST 3 RECORDS")
    print("----------------")

    for record in records[:3]:
        print(record)

    print("\nIngestion test completed successfully.")


if __name__ == "__main__":
    main()
