
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from database.duckdb.connection import (
    get_connection,
    close_connection,
)


PARQUET_FILES = [
    PROJECT_ROOT / "data/processed/aws/aws_billing.parquet",
    PROJECT_ROOT / "data/processed/azure/azure_billing.parquet",
    PROJECT_ROOT / "data/processed/gcp/gcp_billing.parquet",
]

EXPECTED_TOTAL = 54750


def main():
    print("FINOPSFLOW - DUCKDB DATA LOADING")
    print("=" * 45)

    # Verify that all Parquet files exist
    for file_path in PARQUET_FILES:
        if not file_path.is_file():
            raise FileNotFoundError(
                f"Parquet file not found: {file_path}"
            )

    connection = get_connection()

    try:
        # Safely prepare file paths for the SQL query
        parquet_paths = ", ".join(
            "'" + path.as_posix().replace("'", "''") + "'"
            for path in PARQUET_FILES
        )

        # Load all provider files into one analytical table
        query = f"""
            CREATE OR REPLACE TABLE billing_records AS
            SELECT *
            FROM read_parquet(
                [{parquet_paths}],
                union_by_name = true
            )
        """

        connection.execute(query)

        # Verify total records
        total_records = connection.execute(
            "SELECT COUNT(*) FROM billing_records"
        ).fetchone()[0]

        print("\nTABLE CREATION")
        print("-" * 30)
        print("Table: billing_records")
        print(f"Total records: {total_records:,}")

        if total_records != EXPECTED_TOTAL:
            raise RuntimeError(
                f"Expected {EXPECTED_TOTAL} records, "
                f"but found {total_records}."
            )

        # Verify provider distribution
        print("\nPROVIDER DISTRIBUTION")
        print("-" * 30)

        results = connection.execute("""
            SELECT
                cloud_provider,
                COUNT(*) AS record_count
            FROM billing_records
            GROUP BY cloud_provider
            ORDER BY cloud_provider
        """).fetchall()

        for provider, count in results:
            print(f"{provider}: {count:,}")

        # Inspect the resulting table schema
        print("\nTABLE SCHEMA")
        print("-" * 30)

        schema = connection.execute(
            "DESCRIBE billing_records"
        ).fetchall()

        for column in schema:
            print(f"{column[0]}: {column[1]}")

        print("\nVALIDATION: PASSED")
        print("All Parquet records loaded into DuckDB.")

    finally:
        close_connection(connection)


if __name__ == "__main__":
    main()
