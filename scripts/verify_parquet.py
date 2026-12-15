
import sys
from pathlib import Path

import pyarrow.parquet as pq

PROJECT_ROOT = Path(__file__).resolve().parents[1]

PARQUET_FILES = {
    "AWS": PROJECT_ROOT / "data/processed/aws/aws_billing.parquet",
    "Azure": PROJECT_ROOT / "data/processed/azure/azure_billing.parquet",
    "GCP": PROJECT_ROOT / "data/processed/gcp/gcp_billing.parquet",
}


def main():
    total_records = 0

    print("FINOPSFLOW - PARQUET VALIDATION")
    print("=" * 45)

    for provider, file_path in PARQUET_FILES.items():
        if not file_path.exists():
            raise FileNotFoundError(file_path)

        table = pq.read_table(file_path)
        row_count = table.num_rows
        total_records += row_count

        print(f"\n{provider} PARQUET")
        print("-" * 30)
        print(f"Rows: {row_count:,}")
        print(f"Columns: {table.num_columns}")
        print(f"File size: {file_path.stat().st_size:,} bytes")

        print("\nColumn data types:")
        for field in table.schema:
            print(f"{field.name}: {field.type}")

    print("\n" + "=" * 45)
    print(f"Total Parquet records: {total_records:,}")

    if total_records != 54750:
        raise RuntimeError("Parquet record count validation failed.")

    print("Record count validation: PASSED")


if __name__ == "__main__":
    main()
