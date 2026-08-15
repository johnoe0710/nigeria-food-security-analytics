-- Q04 — Top crops by household adoption (national)
-- Which crops do the most Nigerian farming households grow?

SELECT
    crop_name_clean                         AS crop,
    COUNT(DISTINCT hhid)                    AS households_growing,
    COUNT(*)                                AS total_plot_records,
    ROUND(SUM(harvest_qty_kg), 0)           AS total_harvest_kg_sample,
    ROUND(AVG(CASE WHEN harvest_qty_kg > 0
                   THEN harvest_qty_kg END), 1) AS avg_harvest_kg,
    ROUND(100.0 * COUNT(DISTINCT hhid) /
          (SELECT COUNT(DISTINCT hhid)
           FROM fact_crop_harvest
           WHERE harvest_qty_kg > 0), 1)   AS pct_of_all_farming_hh
FROM fact_crop_harvest
WHERE crop_name_clean IS NOT NULL
  AND harvest_qty_kg > 0
  AND harvest_qty_outlier_flag = 0
GROUP BY crop_name_clean
ORDER BY households_growing DESC
LIMIT 20;
