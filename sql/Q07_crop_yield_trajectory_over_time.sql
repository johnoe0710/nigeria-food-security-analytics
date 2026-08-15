-- Q07 — Crop yield trajectory over time
-- Research Question 2: What is the trajectory of each crop's yield?
-- Year-over-year yield change using LAG, plus a 5-year rolling average.

SELECT
    crop_name,
    crop_category,
    year,
    ROUND(yield_kg_ha, 0)                              AS yield_kg_ha,
    ROUND(yield_kg_ha -
          LAG(yield_kg_ha)
              OVER (PARTITION BY crop_name
                    ORDER BY year), 0)                 AS yoy_yield_change,
    ROUND(100.0 * (yield_kg_ha -
          LAG(yield_kg_ha)
              OVER (PARTITION BY crop_name
                    ORDER BY year)) /
          NULLIF(LAG(yield_kg_ha)
              OVER (PARTITION BY crop_name
                    ORDER BY year), 0), 1)             AS yoy_yield_pct_change,
    ROUND(AVG(yield_kg_ha)
              OVER (PARTITION BY crop_name
                    ORDER BY year
                    ROWS BETWEEN 4 PRECEDING
                             AND CURRENT ROW), 0)      AS rolling_5yr_avg_yield
FROM fact_crop_production
WHERE yield_kg_ha IS NOT NULL
  AND yield_kg_ha > 0
  AND imputation_flag = 0
ORDER BY crop_name, year;
