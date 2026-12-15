"""DuckDB connection, table loading and SQL query runner."""
from __future__ import annotations

import re
import time
from pathlib import Path

import duckdb

from project_paths import SCHEMA_SQL


def connect(db_path: Path) -> duckdb.DuckDBPyConnection:
    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    return duckdb.connect(str(db_path))


def load_raw_tables(con, azure_parquet: Path, cloud_parquet: Path) -> dict:
    """(Re)create the raw tables from the Parquet files. Safe to run many times."""
    con.execute(SCHEMA_SQL.read_text())
    counts = {}
    for table, path in [("azure_costs", azure_parquet), ("cloud_budget", cloud_parquet)]:
        con.execute(
            f"CREATE OR REPLACE TABLE raw.{table} AS "
            f"SELECT * FROM read_parquet('{Path(path).as_posix()}')"
        )
        counts[f"raw.{table}"] = con.execute(f"SELECT count(*) FROM raw.{table}").fetchone()[0]
    return counts


def parse_sql_file(sql_path: Path) -> dict[str, str]:
    """Split a .sql file into named queries. Each starts with '-- name: something'."""
    text = Path(sql_path).read_text()
    parts = re.split(r"^--\s*name:\s*(\S+)\s*$", text, flags=re.MULTILINE)
    return {parts[i]: parts[i + 1].strip() for i in range(1, len(parts), 2)}


def run_queries(con, sql_path: Path) -> list[dict]:
    results = []
    for name, sql in parse_sql_file(sql_path).items():
        start = time.perf_counter()
        df = con.execute(sql).df()
        results.append({"name": name, "seconds": time.perf_counter() - start, "data": df})
    return results
