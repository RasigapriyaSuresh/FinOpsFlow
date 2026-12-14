
import csv
import json
import argparse
from pathlib import Path
from collections import Counter
from datetime import datetime


class BillingDatasetProfiler:

    def __init__(self, file_path):
        self.file_path = Path(file_path)
        self.total_rows = 0
        self.columns = []
        self.missing_values = Counter()
        self.sample_records = []

    def validate_file(self):
        if not self.file_path.exists():
            raise FileNotFoundError(
                f"Dataset not found: {self.file_path}"
            )

        if self.file_path.suffix.lower() != ".csv":
            raise ValueError("Only CSV files are supported.")

        print("Dataset file validation successful.")

    def inspect_dataset(self):
        self.validate_file()

        with open(
            self.file_path,
            "r",
            encoding="utf-8-sig",
            newline=""
        ) as file:

            reader = csv.DictReader(file)
            self.columns = reader.fieldnames or []

            if not self.columns:
                raise ValueError("CSV file has no column headers.")

            for row in reader:
                self.total_rows += 1

                for column in self.columns:
                    value = row.get(column)

                    if value is None or not value.strip():
                        self.missing_values[column] += 1

                if len(self.sample_records) < 5:
                    self.sample_records.append(row)

        return self.generate_report()

    def generate_report(self):
        report = {
            "dataset_name": self.file_path.name,
            "inspection_date": datetime.now().isoformat(),
            "total_records": self.total_rows,
            "total_columns": len(self.columns),
            "column_names": self.columns,
            "missing_values": dict(self.missing_values),
            "sample_records": self.sample_records
        }

        return report

    def display_report(self, report):
        print("\n========== BILLING DATASET REPORT ==========")

        print(f"Dataset: {report['dataset_name']}")
        print(f"Total Records: {report['total_records']}")
        print(f"Total Columns: {report['total_columns']}")

        print("\nAvailable Columns:")

        for column in report["column_names"]:
            print(f"- {column}")

        print("\nMissing Values:")

        if report["missing_values"]:
            for column, count in report["missing_values"].items():
                print(f"{column}: {count}")
        else:
            print("No missing values found.")

        print("\nSample Records:")

        for record in report["sample_records"]:
            print(record)

        print("\n============================================")

    def save_report(self, report):
        output_dir = Path("reports")
        output_dir.mkdir(exist_ok=True)

        output_file = output_dir / (
            f"{self.file_path.stem}_profile.json"
        )

        with open(output_file, "w", encoding="utf-8") as file:
            json.dump(report, file, indent=4)

        print(f"\nReport saved to: {output_file}")


def main():
    parser = argparse.ArgumentParser(
        description="FinOpsFlow Billing Dataset Profiler"
    )

    parser.add_argument(
        "--file",
        required=True,
        help="Path to AWS or Azure billing CSV"
    )

    args = parser.parse_args()

    profiler = BillingDatasetProfiler(args.file)

    try:
        report = profiler.inspect_dataset()
        profiler.display_report(report)
        profiler.save_report(report)

    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
