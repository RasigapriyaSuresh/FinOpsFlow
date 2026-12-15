
from pathlib import Path

from ingestion.common import read_csv


def ingest_aws_sample(file_path: str | Path) -> list[dict]:
    """
    Read the synthetic multi-cloud development dataset
    and select records belonging to AWS.

    This is not a native AWS CUR parser.
    """
    columns, records = read_csv(file_path)

    if "cloud_provider" not in columns:
        raise ValueError(
            "Required column 'cloud_provider' is missing."
        )

    aws_records = [
        record
        for record in records
        if record["cloud_provider"]
        and record["cloud_provider"].strip().lower() == "aws"
    ]

    if not aws_records:
        raise ValueError("No AWS records found in the input dataset.")

    return aws_records
