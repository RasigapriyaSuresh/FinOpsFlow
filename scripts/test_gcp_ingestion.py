
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from ingestion.gcp_ingestion import ingest_gcp_sample


DATASET_PATH = (
    PROJECT_ROOT
    / "data"
    / "sample"
    / "cloud_budget_2023"
    / "cloud_budget_2023_dataset.csv"
)


def main():
    print("Testing GCP sample ingestion...")

    gcp_records = ingest_gcp_sample(DATASET_PATH)

    print("\nGCP INGESTION RESULTS")
    print("---------------------")
    print(f"GCP records: {len(gcp_records)}")

    print("\nGCP sample ingestion completed successfully.")


if __name__ == "__main__":
    main()
