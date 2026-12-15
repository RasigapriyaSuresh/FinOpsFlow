
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from database.duckdb.connection import (
    get_connection,
    close_connection,
    DATABASE_PATH,
)


def main():
    print("Testing FinOpsFlow DuckDB connection...")

    connection = get_connection()

    try:
        result = connection.execute(
            "SELECT version()"
        ).fetchone()

        print("\nDUCKDB CONNECTION RESULTS")
        print("-------------------------")
        print(f"DuckDB version: {result[0]}")
        print(f"Database path: {DATABASE_PATH}")

        print("\nConnection established successfully.")

    finally:
        close_connection(connection)


if __name__ == "__main__":
    main()
