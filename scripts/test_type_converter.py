
import sys
from pathlib import Path
from datetime import date
from decimal import Decimal

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from ingestion.common import read_csv
from ingestion.type_converter import convert_records


DATASET_PATH = (
    PROJECT_ROOT
    / "data"
    / "sample"
    / "cloud_budget_2023"
    / "cloud_budget_2023_dataset.csv"
)


def main():
    print("Testing FinOpsFlow data type conversion...")

    columns, records = read_csv(DATASET_PATH)
    converted_records = convert_records(records)

    print("\nDATA TYPE CONVERSION RESULTS")
    print("-" * 40)
    print(f"Total records: {len(converted_records):,}")
    print(f"Total columns: {len(columns)}")

    first_record = converted_records[0]

    print("\nSAMPLE CONVERTED VALUES")
    print("-" * 40)

    for column in [
        "date",
        "year",
        "month",
        "usage_quantity",
        "list_cost",
        "net_cost",
        "is_anomaly",
    ]:
        value = first_record[column]
        print(
            f"{column}: {value} "
            f"(type: {type(value).__name__})"
        )

    assert isinstance(first_record["date"], date)
    assert isinstance(first_record["year"], int)
    assert isinstance(first_record["usage_quantity"], float)
    assert isinstance(first_record["net_cost"], Decimal)
    assert isinstance(first_record["is_anomaly"], bool)

    print("\nAll data type conversion checks passed.")


if __name__ == "__main__":
    main()
