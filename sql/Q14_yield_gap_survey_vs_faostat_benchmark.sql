-- Q14 — Yield gap analysis: survey households vs FAOSTAT benchmark
-- Compares state-level survey yields against the national FAOSTAT average
-- to flag states/crops most behind the benchmark.

WITH survey_yields AS (
    SELECT
        fch.state_id,
        fch.crop_name_clean                             AS crop_name,
        COUNT(DISTINCT fch.hhid)                        AS sample_households,
        ROUND(AVG(CASE
            WHEN fch.harvest_qty_kg > 0
             AND fch.harvested_area_acres > 0
             AND fch.harvest_qty_outlier_flag = 0
             AND fch.harvested_area_outlier_flag = 0
            THEN fch.harvest_qty_kg /
                 (fch.harvested_area_acres * 0.404686)
        END), 0)                                        AS survey_yield_kg_ha
    FROM fact_crop_harvest fch
    WHERE fch.crop_name_clean IS NOT NULL
      AND fch.state_id IS NOT NULL
    GROUP BY fch.state_id, fch.crop_name_clean
    HAVING sample_households >= 10
),
faostat_benchmark AS (
    SELECT
        crop_name,
        ROUND(AVG(yield_kg_ha), 0)                      AS national_avg_yield_kg_ha
    FROM fact_crop_production
    WHERE year >= 2018
      AND yield_kg_ha > 0
    GROUP BY crop_name
)
SELECT
    sy.state_id,
    sy.crop_name,
    sy.sample_households,
    sy.survey_yield_kg_ha,
    fb.national_avg_yield_kg_ha                         AS faostat_benchmark_kg_ha,
    ROUND(sy.survey_yield_kg_ha -
          fb.national_avg_yield_kg_ha, 0)               AS yield_gap_kg_ha,
    ROUND(100.0 * (sy.survey_yield_kg_ha -
          fb.national_avg_yield_kg_ha) /
          NULLIF(fb.national_avg_yield_kg_ha, 0), 1)   AS yield_gap_pct,
    CASE
        WHEN sy.survey_yield_kg_ha < fb.national_avg_yield_kg_ha * 0.70
        THEN 'HIGH PRIORITY'
        WHEN sy.survey_yield_kg_ha < fb.national_avg_yield_kg_ha
        THEN 'BELOW BENCHMARK'
        ELSE 'AT OR ABOVE BENCHMARK'
    END                                                 AS priority_flag
FROM survey_yields sy
JOIN faostat_benchmark fb
  ON LOWER(TRIM(sy.crop_name)) = LOWER(TRIM(fb.crop_name))
WHERE sy.survey_yield_kg_ha IS NOT NULL
ORDER BY yield_gap_pct ASC
LIMIT 30;
