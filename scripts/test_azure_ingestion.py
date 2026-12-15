
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from ingestion.azure_ingestion import ingest_azure_sample


DATASET_PATH = (
    PROJECT_ROOT
    / "data"
    / "sample"
    / "cloud_budget_2023"
    / "cloud_budget_2023_dataset.csv"
)


def main():
    print("Testing Azure sample ingestion...")

    azure_records = ingest_azure_sample(DATASET_PATH)

    print("\nAZURE INGESTION RESULTS")
    print("-----------------------")
    print(f"Azure records: {len(azure_records)}")

    print("\nFIRST AZURE RECORD")
    print("------------------")
    print(azure_records[0])

    print("\nAzure sample ingestion completed successfully.")


if __name__ == "__main__":
    main()
