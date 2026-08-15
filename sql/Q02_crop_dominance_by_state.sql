-- Q02 — Crop dominance by state
-- Which crops dominate each state, by households growing and total harvest volume?

SELECT
    state_id                                AS state,
    crop_name_clean                         AS crop,
    COUNT(DISTINCT hhid)                    AS households_growing,
    ROUND(SUM(harvest_qty_kg), 0)           AS total_harvest_kg,
    ROUND(AVG(CASE WHEN harvest_qty_kg > 0
                   THEN harvest_qty_kg END), 1) AS avg_harvest_kg_per_hh
FROM fact_crop_harvest
WHERE crop_name_clean IS NOT NULL
  AND harvest_qty_kg > 0
  AND harvest_qty_outlier_flag = 0
  AND state_id IS NOT NULL
GROUP BY state_id, crop_name_clean
ORDER BY state_id, households_growing DESC;
