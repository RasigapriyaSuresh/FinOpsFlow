
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq


def write_parquet(
    records: list[dict],
    output_path: str | Path
) -> Path:
    """
    Convert records into an Apache Parquet file.

    The original records are not modified.
    """
    if not records:
        raise ValueError("Cannot create Parquet file from empty records.")

    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    try:
        table = pa.Table.from_pylist(records)
        pq.write_table(
            table,
            path,
            compression="snappy"
        )
    except (pa.ArrowException, OSError, ValueError) as error:
        raise RuntimeError(
            f"Failed to write Parquet file: {path}"
        ) from error

    return path


def read_parquet(file_path: str | Path) -> pa.Table:
    """
    Read an existing Parquet file.
    """
    path = Path(file_path)

    if not path.exists() or not path.is_file():
        raise FileNotFoundError(f"Parquet file not found: {path}")

    if path.suffix.lower() != ".parquet":
        raise ValueError("Expected a .parquet file.")

    return pq.read_table(path)
