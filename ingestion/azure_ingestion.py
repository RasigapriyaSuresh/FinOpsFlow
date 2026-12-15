
from pathlib import Path

from ingestion.common import read_csv


def ingest_azure_sample(file_path: str | Path) -> list[dict]:
    """
    Read the synthetic multi-cloud development dataset
    and select records belonging to Azure.

    This is not a native Azure billing export parser.
    """
    columns, records = read_csv(file_path)

    if "cloud_provider" not in columns:
        raise ValueError(
            "Required column 'cloud_provider' is missing."
        )

    azure_records = [
        record
        for record in records
        if record["cloud_provider"]
        and record["cloud_provider"].strip().lower() == "azure"
    ]

    if not azure_records:
        raise ValueError("No Azure records found in the input dataset.")

    return azure_records
