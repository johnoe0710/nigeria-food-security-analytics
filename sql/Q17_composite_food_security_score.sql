-- Q17 — Composite food security score per year (Central Research Question)
-- Multi-dimension food security index combining availability + import exposure + welfare.
-- Score range: 0–100, higher = more food secure. Restricted to 2010–2023.

WITH kcal_data AS (
    SELECT year, SUM(value) AS kcal_per_capita_day
    FROM fact_food_balance
    WHERE metric_element = 'Food supply (kcal/capita/day)'
    GROUP BY year
),
import_data AS (
    SELECT year, ROUND(SUM(trade_value_usd)/1000000.0, 2) AS food_import_musd
    FROM fact_trade
    WHERE trade_flow = 'Import'
    GROUP BY year
),
production_data AS (
    SELECT year, ROUND(SUM(production_tonnes)/1000000.0, 2) AS national_production_mt
    FROM fact_crop_production
    GROUP BY year
),
welfare_data AS (
    SELECT year, ROUND(AVG(value), 2) AS undernourishment_pct
    FROM stg_wdi_indicators
    WHERE series_code = 'SN.ITK.DEFC.ZS'
    GROUP BY year
),
population_data AS (
    SELECT year, ROUND(AVG(value), 2) AS population_millions
    FROM stg_wdi_indicators
    WHERE series_code = 'SP.POP.TOTL'
    GROUP BY year
)
SELECT
    k.year,
    ROUND(k.kcal_per_capita_day, 2)        AS kcal_per_capita_day,
    COALESCE(i.food_import_musd, 0)         AS food_import_musd,
    COALESCE(w.undernourishment_pct, 0)     AS undernourishment_pct,
    COALESCE(pop.population_millions, 0)    AS population_millions,
    ROUND(p.national_production_mt, 2)      AS national_production_mt,
    CASE
        WHEN k.kcal_per_capita_day >= 2500 THEN 40
        WHEN k.kcal_per_capita_day >= 2300 THEN 35
        WHEN k.kcal_per_capita_day >= 2100 THEN 30
        ELSE 20
    END AS availability_score,
    CASE
        WHEN COALESCE(i.food_import_musd,0) < 3000 THEN 30
        WHEN COALESCE(i.food_import_musd,0) < 6000 THEN 20
        WHEN COALESCE(i.food_import_musd,0) < 9000 THEN 15
        ELSE 10
    END AS sufficiency_score,
    CASE
        WHEN COALESCE(w.undernourishment_pct,0) < 5  THEN 30
        WHEN COALESCE(w.undernourishment_pct,0) < 10 THEN 27
        WHEN COALESCE(w.undernourishment_pct,0) < 15 THEN 25
        WHEN COALESCE(w.undernourishment_pct,0) < 20 THEN 24
        ELSE 20
    END AS welfare_score,
    ROUND(
        CASE WHEN k.kcal_per_capita_day >= 2500 THEN 40
             WHEN k.kcal_per_capita_day >= 2300 THEN 35
             WHEN k.kcal_per_capita_day >= 2100 THEN 30
             ELSE 20 END
        +
        CASE WHEN COALESCE(i.food_import_musd,0) < 3000 THEN 30
             WHEN COALESCE(i.food_import_musd,0) < 6000 THEN 20
             WHEN COALESCE(i.food_import_musd,0) < 9000 THEN 15
             ELSE 10 END
        +
        CASE WHEN COALESCE(w.undernourishment_pct,0) < 5  THEN 30
             WHEN COALESCE(w.undernourishment_pct,0) < 10 THEN 27
             WHEN COALESCE(w.undernourishment_pct,0) < 15 THEN 25
             WHEN COALESCE(w.undernourishment_pct,0) < 20 THEN 24
             ELSE 20 END
    , 1) AS composite_fs_score
FROM kcal_data k
LEFT JOIN import_data i ON k.year = i.year
LEFT JOIN production_data p ON k.year = p.year
LEFT JOIN welfare_data w ON k.year = w.year
LEFT JOIN population_data pop ON k.year = pop.year
WHERE k.year BETWEEN 2010 AND 2023
ORDER BY k.year;
