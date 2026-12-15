
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from ingestion.common import read_csv
from ingestion.aws_ingestion import ingest_aws_sample
from ingestion.azure_ingestion import ingest_azure_sample
from ingestion.gcp_ingestion import ingest_gcp_sample


DATASET_PATH = (
    PROJECT_ROOT
    / "data"
    / "sample"
    / "cloud_budget_2023"
    / "cloud_budget_2023_dataset.csv"
)


def main():
    print("=" * 55)
    print("FINOPSFLOW - UNIFIED INGESTION PIPELINE")
    print("=" * 55)

    # Read the complete source dataset
    _, all_records = read_csv(DATASET_PATH)

    # Ingest records by provider
    aws_records = ingest_aws_sample(DATASET_PATH)
    azure_records = ingest_azure_sample(DATASET_PATH)
    gcp_records = ingest_gcp_sample(DATASET_PATH)

    # Calculate provider counts
    provider_counts = {
        "AWS": len(aws_records),
        "Azure": len(azure_records),
        "GCP": len(gcp_records),
    }

    total_ingested = sum(provider_counts.values())
    total_source = len(all_records)

    print("\nPROVIDER INGESTION SUMMARY")
    print("-" * 35)

    for provider, count in provider_counts.items():
        print(f"{provider:<10}: {count:,} records")

    print("-" * 35)
    print(f"{'Total':<10}: {total_ingested:,} records")
    print(f"{'Source':<10}: {total_source:,} records")

    # Validate the ingestion totals
    if total_ingested != total_source:
        raise RuntimeError(
            "Ingestion validation failed: provider counts "
            "do not match the source record count."
        )

    print("\nVALIDATION: PASSED")
    print("All source records are accounted for.")

    print("\nUnified ingestion pipeline completed successfully.")


if __name__ == "__main__":
    main()
