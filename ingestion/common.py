
from pathlib import Path
import csv
from typing import Any


def validate_file(file_path: str | Path) -> Path:
    """
    Validate that the input file exists and is a CSV file.
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")

    if not path.is_file():
        raise ValueError(f"Input path is not a file: {path}")

    if path.suffix.lower() != ".csv":
        raise ValueError(f"Expected a CSV file, received: {path.suffix}")

    return path


def read_csv(file_path: str | Path) -> tuple[list[str], list[dict[str, Any]]]:
    """
    Read a CSV file and return its column names and records.
    Empty or whitespace-only cells are represented as None.
    """
    path = validate_file(file_path)

    try:
        with path.open(
            mode="r",
            encoding="utf-8-sig",
            newline=""
        ) as csv_file:

            reader = csv.DictReader(csv_file)

            if not reader.fieldnames:
                raise ValueError(f"CSV file has no header: {path}")

            columns = [column.strip() for column in reader.fieldnames]

            if any(not column for column in columns):
                raise ValueError(f"CSV contains an empty column name: {path}")

            if len(columns) != len(set(columns)):
                raise ValueError(f"CSV contains duplicate column names: {path}")

            records = []

            for row_number, row in enumerate(reader, start=2):
                if None in row:
                    raise ValueError(
                        f"Unexpected extra values at row {row_number} in {path}"
                    )

                cleaned_row = {}

                for column in columns:
                    value = row.get(column)

                    if value is None or not value.strip():
                        cleaned_row[column] = None
                    else:
                        cleaned_row[column] = value.strip()

                records.append(cleaned_row)

            return columns, records

    except UnicodeDecodeError as error:
        raise ValueError(f"Unable to decode CSV file: {path}") from error


def profile_records(
    columns: list[str],
    records: list[dict[str, Any]]
) -> dict[str, Any]:
    """
    Generate a basic data-quality profile.
    """
    missing_values = {
        column: sum(
            1 for record in records
            if record.get(column) is None
        )
        for column in columns
    }

    missing_values = {
        column: count
        for column, count in missing_values.items()
        if count > 0
    }

    return {
        "total_rows": len(records),
        "total_columns": len(columns),
        "missing_values": missing_values
    }
