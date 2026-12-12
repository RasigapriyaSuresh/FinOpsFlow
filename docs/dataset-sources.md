
# FinOpsFlow – Dataset Sources

## 1. Overview

FinOpsFlow requires cloud billing datasets and application telemetry data to implement multi-cloud cost standardization and unit economics.

The initial datasets will be identified and obtained from Kaggle, as instructed by the internship organization.

## 2. Required Datasets

### 2.1 AWS Billing Dataset

Required information:

- Usage start and end dates.
- Cloud service names.
- Account identifiers.
- Resource identifiers.
- Usage quantities.
- Billing costs.
- Currency information.

Kaggle search:

https://www.kaggle.com/datasets?search=AWS+cloud+cost+billing

### 2.2 Azure Billing Dataset

Required information:

- Billing dates.
- Resource identifiers.
- Service names.
- Resource groups.
- Usage quantities.
- Cost information.
- Currency information.

Kaggle search:

https://www.kaggle.com/datasets?search=Azure+cloud+cost+billing

### 2.3 Application Telemetry Dataset

Required information:

- Date.
- Daily Active Users.
- Premium Users.
- API Calls.
- Application or business unit identifiers, where available.

Kaggle search:

https://www.kaggle.com/datasets?search=daily+active+users+app+usage

## 3. Dataset Selection Criteria

Datasets will be evaluated based on:

- Availability of relevant billing columns.
- Data quality and completeness.
- Dataset size and format.
- Compatibility with FOCUS normalization.
- Availability of licensing information.
- Suitability for analytical queries.

## 4. Dataset Processing

The selected datasets will be:

1. Downloaded from their original sources.
2. Inspected for schema and data quality.
3. Stored in the raw data layer.
4. Processed using Python and Apache Arrow.
5. Converted into Parquet format where appropriate.
6. Standardized using the FOCUS 1.0 schema.

## 5. Dataset Tracking

| Dataset | Provider | Status |
|---|---|---|
| AWS Billing | AWS | Pending selection |
| Azure Billing | Azure | Pending selection |
| Application Telemetry | Application | Pending selection |

## 6. Data Usage and Licensing

All datasets will be used according to their respective licenses and usage conditions.

Dataset source links and relevant attribution details will be maintained in this document.

No confidential company billing data, credentials, or personal information will be committed to the public repository.
