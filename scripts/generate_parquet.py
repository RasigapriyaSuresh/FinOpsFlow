
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from ingestion.aws_ingestion import ingest_aws_sample
from ingestion.azure_ingestion import ingest_azure_sample
from ingestion.gcp_ingestion import ingest_gcp_sample
from ingestion.type_converter import convert_records
from ingestion.parquet_writer import write_parquet


DATASET_PATH = (
    PROJECT_ROOT
    / "data"
    / "sample"
    / "cloud_budget_2023"
    / "cloud_budget_2023_dataset.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "data" / "processed"


def main():
    print("FINOPSFLOW - TYPED PARQUET GENERATION")
    print("=" * 45)

    provider_data = {
        "aws": ingest_aws_sample(DATASET_PATH),
        "azure": ingest_azure_sample(DATASET_PATH),
        "gcp": ingest_gcp_sample(DATASET_PATH),
    }

    total_records = 0

    for provider, records in provider_data.items():

        print(f"\nProcessing {provider.upper()} records...")

        # Convert string values into appropriate data types
        converted_records = convert_records(records)

        # Generate Parquet file
        output_path = (
            OUTPUT_DIR
            / provider
            / f"{provider}_billing.parquet"
        )

        saved_path = write_parquet(
            converted_records,
            output_path
        )

        total_records += len(converted_records)

        print(f"Records: {len(converted_records):,}")
        print(f"Saved: {saved_path.relative_to(PROJECT_ROOT)}")

    print("\n" + "=" * 45)
    print(f"Total records written: {total_records:,}")
    print("Typed Parquet generation completed successfully.")


if __name__ == "__main__":
    main()
