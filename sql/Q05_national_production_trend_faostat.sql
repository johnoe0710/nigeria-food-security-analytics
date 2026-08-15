-- Q05 — National food production trend, 2000–2023 (FAOSTAT)
-- Research Question 1: How has total production changed over time?
-- FAOSTAT is the authoritative national series.

SELECT
    year,
    COUNT(DISTINCT crop_name)                           AS crops_reported,
    ROUND(SUM(production_tonnes) / 1000000.0, 2)       AS total_production_mt,
    ROUND(SUM(area_harvested_ha) / 1000000.0, 2)       AS total_area_mha,
    ROUND(SUM(production_tonnes) /
          NULLIF(SUM(area_harvested_ha), 0), 0)         AS national_avg_yield_kg_ha,
    ROUND(100.0 * (SUM(production_tonnes) -
          LAG(SUM(production_tonnes))
              OVER (ORDER BY year)) /
          NULLIF(LAG(SUM(production_tonnes))
              OVER (ORDER BY year), 0), 1)              AS yoy_growth_pct
FROM fact_crop_production
WHERE production_tonnes IS NOT NULL
  AND imputation_flag = 0
GROUP BY year
ORDER BY year;
