
from pathlib import Path

from ingestion.common import read_csv


def ingest_gcp_sample(file_path: str | Path) -> list[dict]:
    """
    Read the synthetic multi-cloud development dataset
    and select records belonging to GCP.

    This is not a native Google Cloud Billing export parser.
    """
    columns, records = read_csv(file_path)

    if "cloud_provider" not in columns:
        raise ValueError(
            "Required column 'cloud_provider' is missing."
        )

    gcp_records = [
        record
        for record in records
        if record["cloud_provider"]
        and record["cloud_provider"].strip().lower() == "gcp"
    ]

    if not gcp_records:
        raise ValueError("No GCP records found in the input dataset.")

    return gcp_records
