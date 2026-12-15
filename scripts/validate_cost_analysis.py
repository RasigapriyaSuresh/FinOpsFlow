
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from database.duckdb.connection import (
    get_connection,
    close_connection,
)


def main():
    print("FINOPSFLOW - FINANCIAL RECONCILIATION")
    print("=" * 55)

    connection = get_connection()

    try:
        # 1. Overall source table totals
        source = connection.execute("""
            SELECT
                COUNT(*) AS total_records,
                SUM(net_cost) AS total_net_cost,
                SUM(list_cost) AS total_list_cost,
                SUM(amortized_cost) AS total_amortized_cost
            FROM billing_records
        """).fetchone()

        # 2. Monthly grouped totals
        monthly = connection.execute("""
            SELECT
                COUNT(*) AS monthly_groups,
                SUM(total_records) AS grouped_records,
                SUM(total_net_cost) AS grouped_net_cost,
                SUM(total_list_cost) AS grouped_list_cost,
                SUM(total_amortized_cost) AS grouped_amortized_cost
            FROM (
                SELECT
                    year,
                    month,
                    cloud_provider,
                    currency,
                    COUNT(*) AS total_records,
                    SUM(net_cost) AS total_net_cost,
                    SUM(list_cost) AS total_list_cost,
                    SUM(amortized_cost) AS total_amortized_cost
                FROM billing_records
                GROUP BY year, month, cloud_provider, currency
            ) monthly_summary
        """).fetchone()

        print("\nSOURCE TABLE TOTALS")
        print("-" * 35)
        print(f"Records: {source[0]:,}")
        print(f"Net cost: {source[1]}")
        print(f"List cost: {source[2]}")
        print(f"Amortized cost: {source[3]}")

        print("\nMONTHLY GROUP TOTALS")
        print("-" * 35)
        print(f"Monthly groups: {monthly[0]}")
        print(f"Grouped records: {monthly[1]:,}")
        print(f"Grouped net cost: {monthly[2]}")
        print(f"Grouped list cost: {monthly[3]}")
        print(f"Grouped amortized cost: {monthly[4]}")

        # 3. Missing financial values
        null_counts = connection.execute("""
            SELECT
                COUNT(*) FILTER (WHERE net_cost IS NULL),
                COUNT(*) FILTER (WHERE list_cost IS NULL),
                COUNT(*) FILTER (WHERE amortized_cost IS NULL)
            FROM billing_records
        """).fetchone()

        print("\nMISSING FINANCIAL VALUES")
        print("-" * 35)
        print(f"net_cost: {null_counts[0]}")
        print(f"list_cost: {null_counts[1]}")
        print(f"amortized_cost: {null_counts[2]}")

        # 4. Reconciliation checks
        checks = {
            "Record counts match": source[0] == monthly[1],
            "Net cost totals match": source[1] == monthly[2],
            "List cost totals match": source[2] == monthly[3],
            "Amortized cost totals match": source[3] == monthly[4],
            "No missing net_cost": null_counts[0] == 0,
            "No missing list_cost": null_counts[1] == 0,
            "No missing amortized_cost": null_counts[2] == 0,
        }

        print("\nRECONCILIATION CHECKS")
        print("-" * 35)

        for description, passed in checks.items():
            print(f"{description}: {'PASSED' if passed else 'FAILED'}")

        if not all(checks.values()):
            raise RuntimeError("Financial reconciliation failed.")

        print("\nALL RECONCILIATION CHECKS PASSED.")

    finally:
        close_connection(connection)


if __name__ == "__main__":
    main()
