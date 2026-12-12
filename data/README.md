
# FinOpsFlow – Data Directory

This directory contains the datasets used by the FinOpsFlow cloud cost analytics pipeline.

## Directory Structure

```text
data/
├── raw/
│   ├── aws/
│   └── azure/
├── processed/
├── sample/
└── README.md
```

## Directory Responsibilities

### raw/

Stores original AWS and Azure billing datasets downloaded from approved sources.

### processed/

Stores cleaned, transformed, and standardized datasets.

### sample/

Contains small, non-confidential sample datasets used for testing and demonstration.

## Data Processing Workflow

1. Download the selected Kaggle datasets.
2. Preserve original source files in the local raw directory.
3. Inspect the source schema.
4. Process the data using Python and Apache Arrow.
5. Convert suitable datasets into Parquet.
6. Apply FOCUS 1.0 standardization.
7. Store validated outputs in the processed directory.

## Important Notes

- Large datasets should remain outside the public GitHub repository.
- Never upload confidential billing information.
- Do not commit API keys or access tokens.
- Include dataset attribution and licensing details.
- Only upload small sample files when permitted by the dataset license.

See `docs/dataset-sources.md` for dataset selection and source information.
