-- Q06 — Top 10 crops by national production volume (FAOSTAT)
-- Research Question 5: Which crops dominate Nigeria's food system?

SELECT
    crop_name,
    crop_category,
    ROUND(SUM(production_tonnes) / 1000000.0, 1)       AS total_production_mt,
    ROUND(AVG(yield_kg_ha), 0)                          AS avg_yield_kg_ha,
    ROUND(AVG(area_harvested_ha) / 1000000.0, 2)       AS avg_area_mha,
    COUNT(DISTINCT year)                                AS years_reported,
    ROUND(100.0 * SUM(production_tonnes) /
          SUM(SUM(production_tonnes)) OVER (), 1)       AS pct_of_total_production
FROM fact_crop_production
WHERE production_tonnes IS NOT NULL
GROUP BY crop_name, crop_category
ORDER BY total_production_mt DESC
LIMIT 10;
