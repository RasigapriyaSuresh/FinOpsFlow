
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from database.duckdb.connection import (
    get_connection,
    close_connection,
)


QUERY_PATH = (
    PROJECT_ROOT
    / "database"
    / "queries"
    / "week1_queries.sql"
)


def main():
    print("FINOPSFLOW - MONTHLY CLOUD COST ANALYSIS")
    print("=" * 65)

    if not QUERY_PATH.is_file():
        raise FileNotFoundError(QUERY_PATH)

    query = QUERY_PATH.read_text(encoding="utf-8")

    connection = get_connection()

    try:
        result = connection.execute(query).fetchdf()

        print("\nMONTHLY CLOUD COST SUMMARY")
        print("-" * 65)

        if result.empty:
            print("No billing records found.")
        else:
            print(result.to_string(index=False))

        print("\nTotal monthly provider groups:", len(result))
        print("\nSQL analysis completed successfully.")

    finally:
        close_connection(connection)


if __name__ == "__main__":
    main()
