
# FOCUS 1.0 – Billing Data Standardization

## 1. Overview

FinOpsFlow uses the FinOps Open Cost and Usage Specification (FOCUS 1.0) to standardize billing information from multiple cloud service providers.

The objective is to transform provider-specific billing records into a consistent structure that supports unified financial analysis.

## 2. Supported Data Sources

- Amazon Web Services (AWS) Cost and Usage Reports.
- Microsoft Azure Cost Management billing datasets.

## 3. Standardization Approach

The normalization process consists of:

1. Reading raw billing files.
2. Identifying provider-specific columns.
3. Mapping source fields to applicable FOCUS columns.
4. Applying appropriate data types.
5. Handling missing and invalid values.
6. Validating normalized records.
7. Exporting standardized data into Parquet.

## 4. Initial Field Mapping Candidates

| AWS Source Field | Azure Source Field | FOCUS Column Candidate |
|---|---|---|
| lineItem/UsageStartDate | Date | BillingPeriodStart |
| lineItem/UsageEndDate | Date | BillingPeriodEnd |
| lineItem/UnblendedCost | Cost | BilledCost |
| lineItem/UsageAmount | Quantity | ConsumedQuantity |
| lineItem/ResourceId | ResourceId | ResourceId |
| product/ProductName | ServiceName | ServiceName |

**Important:** These are preliminary mapping candidates, not a certified FOCUS 1.0 mapping. Actual mappings will be verified against the source dataset semantics and the official FOCUS 1.0 specification before implementation.

## 5. Validation Requirements

- Required column validation.
- Data type validation.
- Null value checks.
- Currency and cost consistency checks.
- Resource identification checks.
- Cross-provider schema consistency.

## 6. Expected Output

A standardized billing dataset that allows AWS and Azure expenditure to be analyzed using a common schema.

## 7. Reference

Official FOCUS specification:

https://focus.finops.org/
