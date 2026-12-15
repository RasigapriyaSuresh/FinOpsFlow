
from datetime import date
from decimal import Decimal, InvalidOperation
from typing import Any


INTEGER_COLUMNS = {
    "year",
    "month",
    "day",
    "day_of_week",
}

BOOLEAN_COLUMNS = {
    "is_month_start",
    "is_month_end",
    "is_anomaly",
}

FLOAT_COLUMNS = {
    "usage_quantity",
    "savings_plan_coverage_pct",
    "reserved_instance_coverage_pct",
    "discount_rate_pct",
    "budget_utilization_pct",
    "cost_variance_7d_pct",
    "cost_variance_30d_pct",
    "anomaly_score",
}

DECIMAL_COLUMNS = {
    "list_cost",
    "discount_amount",
    "net_cost",
    "on_demand_cost",
    "reserved_savings",
    "savings_plan_savings",
    "spot_savings",
    "amortized_cost",
    "forecast_monthly_cost",
    "budget_amount",
}


def convert_value(column: str, value: Any) -> Any:
    """
    Convert a CSV string into the appropriate Python data type.
    Missing values remain None.
    """
    if value is None:
        return None

    value = str(value).strip()

    if not value:
        return None

    try:
        if column == "date":
            return date.fromisoformat(value)

        if column in INTEGER_COLUMNS:
            return int(value)

        if column in BOOLEAN_COLUMNS:
            if value in {"1", "true", "True"}:
                return True
            if value in {"0", "false", "False"}:
                return False
            raise ValueError(f"Invalid Boolean value: {value}")

        if column in FLOAT_COLUMNS:
            return float(value)

        if column in DECIMAL_COLUMNS:
            return Decimal(value)

        return value

    except (ValueError, InvalidOperation) as error:
        raise ValueError(
            f"Invalid value in column '{column}': {value}"
        ) from error


def convert_records(
    records: list[dict[str, Any]]
) -> list[dict[str, Any]]:
    """
    Convert all records according to the defined column types.
    """
    converted_records = []

    for row_number, record in enumerate(records, start=1):
        converted_record = {}

        for column, value in record.items():
            try:
                converted_record[column] = convert_value(
                    column, value
                )
            except ValueError as error:
                raise ValueError(
                    f"Data conversion failed at record {row_number}: {error}"
                ) from error

        converted_records.append(converted_record)

    return converted_records
