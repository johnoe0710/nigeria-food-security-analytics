-- Q08 — Growing vs declining crop classification
-- Research Question 2: Which crops require urgent intervention?
-- Classifies each crop using 2010 vs 2022 production comparison.

WITH crop_endpoints AS (
    SELECT
        crop_name,
        crop_category,
        SUM(CASE WHEN year = 2010 THEN production_tonnes END) AS prod_2010,
        SUM(CASE WHEN year = 2015 THEN production_tonnes END) AS prod_2015,
        SUM(CASE WHEN year = 2022 THEN production_tonnes END) AS prod_2022,
        SUM(CASE WHEN year = 2010 THEN yield_kg_ha END)       AS yield_2010,
        SUM(CASE WHEN year = 2022 THEN yield_kg_ha END)       AS yield_2022,
        SUM(CASE WHEN year = 2010 THEN area_harvested_ha END) AS area_2010,
        SUM(CASE WHEN year = 2022 THEN area_harvested_ha END) AS area_2022
    FROM fact_crop_production
    WHERE production_tonnes IS NOT NULL
    GROUP BY crop_name, crop_category
)
SELECT
    crop_name,
    crop_category,
    ROUND(prod_2010 / 1000.0, 0)                        AS prod_2010_kt,
    ROUND(prod_2022 / 1000.0, 0)                        AS prod_2022_kt,
    ROUND((prod_2022 - prod_2010) /
          NULLIF(prod_2010, 0) * 100, 1)                AS production_change_pct,
    ROUND((yield_2022 - yield_2010) /
          NULLIF(yield_2010, 0) * 100, 1)               AS yield_change_pct,
    ROUND((area_2022 - area_2010) /
          NULLIF(area_2010, 0) * 100, 1)                AS area_change_pct,
    CASE
        WHEN (prod_2022 - prod_2010) /
             NULLIF(prod_2010, 0) > 0.15
        THEN 'GROWING'
        WHEN (prod_2022 - prod_2010) /
             NULLIF(prod_2010, 0) < -0.15
        THEN 'DECLINING'
        ELSE 'STABLE'
    END                                                 AS trend_label,
    CASE
        WHEN (yield_2022 - yield_2010) /
             NULLIF(yield_2010, 0) > 0.10
        THEN 'YIELD IMPROVING'
        WHEN (yield_2022 - yield_2010) /
             NULLIF(yield_2010, 0) < -0.10
        THEN 'YIELD DECLINING'
        ELSE 'YIELD STABLE'
    END                                                 AS yield_trend
FROM crop_endpoints
WHERE prod_2010 > 0 AND prod_2022 > 0
ORDER BY production_change_pct DESC;
