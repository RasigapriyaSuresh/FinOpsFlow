
-- FinOpsFlow: Monthly Cloud Cost Analysis
-- Source: billing_records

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
GROUP BY
    year,
    month,
    cloud_provider,
    currency
ORDER BY
    year,
    month,
    cloud_provider,
    currency;
