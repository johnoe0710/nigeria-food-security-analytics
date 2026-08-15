-- Q16 — Import dependency trend direction
-- Business Question 3: Is Nigeria becoming more or less import dependent?
-- 3-year rolling average plus a 3-year-ago lag comparison reveals the direction.

WITH annual_trade AS (
    SELECT
        year,
        commodity_description,
        SUM(trade_value_usd)        AS annual_value_usd,
        SUM(net_weight_kg)          AS annual_weight_kg
    FROM fact_trade
    WHERE trade_flow = 'Import'
      AND trade_value_usd > 0
    GROUP BY year, commodity_description
),
with_rolling AS (
    SELECT
        a.commodity_description,
        a.year,
        a.annual_value_usd,
        a.annual_weight_kg,
        ROUND(a.annual_value_usd / 1000000.0, 1)    AS import_musd,
        ROUND(a.annual_weight_kg / 1000000.0, 1)    AS import_mt,
        ROUND(AVG(a.annual_value_usd / 1000000.0)
              OVER (PARTITION BY a.commodity_description
                    ORDER BY a.year
                    ROWS BETWEEN 2 PRECEDING
                             AND CURRENT ROW), 1)   AS rolling_3yr_avg_musd,
        (SELECT b.annual_value_usd
         FROM annual_trade b
         WHERE b.commodity_description = a.commodity_description
           AND b.year = a.year - 3)                 AS value_3yr_ago
    FROM annual_trade a
)
SELECT
    commodity_description,
    year,
    import_musd,
    import_mt,
    rolling_3yr_avg_musd,
    CASE
        WHEN value_3yr_ago IS NULL
        THEN 'INSUFFICIENT DATA'
        WHEN annual_value_usd > value_3yr_ago * 1.10
        THEN 'INCREASING DEPENDENCY'
        WHEN annual_value_usd < value_3yr_ago * 0.90
        THEN 'DECREASING DEPENDENCY'
        ELSE 'STABLE'
    END                                             AS dependency_direction
FROM with_rolling
ORDER BY commodity_description, year;
