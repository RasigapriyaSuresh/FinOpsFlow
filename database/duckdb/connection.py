
from pathlib import Path
import duckdb


PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATABASE_DIR = PROJECT_ROOT / "data" / "warehouse"
DATABASE_PATH = DATABASE_DIR / "finopsflow.duckdb"


def get_connection():
    """
    Create or open the FinOpsFlow DuckDB database.
    """
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    connection = duckdb.connect(
        database=str(DATABASE_PATH)
    )

    return connection


def close_connection(connection):
    """
    Safely close the DuckDB connection.
    """
    if connection is not None:
        connection.close()
