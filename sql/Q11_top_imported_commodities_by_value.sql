-- Q11 — Top imported food commodities by value
-- Research Question 4: Which imported commodities fill supply gaps?

SELECT
    commodity_description,
    COUNT(DISTINCT year)                                AS years_present,
    COUNT(DISTINCT partner_country)                     AS source_countries,
    ROUND(SUM(trade_value_usd) / 1000000.0, 1)         AS total_import_musd,
    ROUND(SUM(net_weight_kg) / 1000000.0, 1)           AS total_weight_mt,
    ROUND(AVG(trade_value_usd /
          NULLIF(net_weight_kg, 0)), 2)                 AS avg_price_usd_per_kg,
    MIN(year)                                           AS first_year,
    MAX(year)                                           AS last_year
FROM fact_trade
WHERE trade_flow = 'Import'
  AND trade_value_usd > 0
GROUP BY commodity_description
ORDER BY total_import_musd DESC
LIMIT 20;
