
# Week 1 - Dataset Profile and Data Quality Report

## 1. Cloud Budget Dataset

- Dataset: Cloud Budget Dataset
- Type: Synthetic multi-cloud billing data
- Records: 54,750
- Columns: 40
- Missing values: 0
- Duplicate rows: 0
- Status: Passed initial data-quality checks

## 2. FOCUS Sample Dataset

- Dataset: FOCUS 1.0 Sample Data
- Records: 10,000
- Columns: 44
- Missing-value records: 68
- Duplicate rows: 0
- Providers: AWS, Microsoft, Oracle

## 3. Missing Value Analysis

All 68 records containing missing values belong to Oracle.

The following fields have 68 missing values each:

- BillingAccountName
- CommitmentDiscountCategory
- CommitmentDiscountId
- CommitmentDiscountName
- CommitmentDiscountType
- PricingCategory
- ResourceName
- SkuPriceId

Additional missing values:

- AvailabilityZone: 7
- ServiceCategory: 1
- ListUnitPrice: 1

## 4. Data Cleaning Decisions

- Preserve original source datasets.
- Do not delete records solely because optional fields are missing.
- Preserve missing values until their business meaning is verified.
- Do not replace missing cost values with zero without validation.
- Perform schema and data-type validation before transformation.

## 5. Conclusion

Both datasets passed initial duplicate checks.

The Cloud Budget Dataset has no missing values in the initial inspection.

The FOCUS sample has missing values concentrated in Oracle records. These require semantic validation before cleaning.

These findings establish the baseline for the FinOpsFlow Week 1 ingestion pipeline.
