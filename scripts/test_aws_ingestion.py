
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from ingestion.aws_ingestion import ingest_aws_sample


DATASET_PATH = (
    PROJECT_ROOT
    / "data"
    / "sample"
    / "cloud_budget_2023"
    / "cloud_budget_2023_dataset.csv"
)


def main():
    print("Testing AWS sample ingestion...")

    aws_records = ingest_aws_sample(DATASET_PATH)

    print("\nAWS INGESTION RESULTS")
    print("---------------------")
    print(f"AWS records: {len(aws_records)}")

    print("\nFIRST AWS RECORD")
    print("----------------")
    print(aws_records[0])

    print("\nAWS sample ingestion completed successfully.")


if __name__ == "__main__":
    main()
