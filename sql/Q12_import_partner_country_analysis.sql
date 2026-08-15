-- Q12 — Which countries supply Nigeria's food imports?
-- Research Question 4: Which countries supply Nigeria's imports?
-- Concentration risk analysis via cumulative share of import value.

SELECT
    partner_country,
    COUNT(DISTINCT commodity_description)               AS commodities_supplied,
    ROUND(SUM(trade_value_usd) / 1000000.0, 1)         AS total_import_musd,
    ROUND(100.0 * SUM(trade_value_usd) /
          SUM(SUM(trade_value_usd)) OVER (), 1)         AS pct_of_total_imports,
    ROUND(SUM(SUM(trade_value_usd)) OVER (
          ORDER BY SUM(trade_value_usd) DESC
          ROWS BETWEEN UNBOUNDED PRECEDING
                   AND CURRENT ROW) /
          SUM(SUM(trade_value_usd)) OVER () * 100
    , 1)                                               AS cumulative_pct,
    MIN(year)                                           AS first_year,
    MAX(year)                                           AS last_year
FROM fact_trade
WHERE trade_flow = 'Import'
  AND trade_value_usd > 0
  AND partner_country NOT IN ('World', 'Areas NES')
GROUP BY partner_country
ORDER BY total_import_musd DESC
LIMIT 20;
