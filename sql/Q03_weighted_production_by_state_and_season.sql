-- Q03 — Weighted production by state and season
-- Note: final_weight lives in dim_household; this query uses fact_crop_harvest alone
-- (no join to dim_household), so figures here are sample-level, not population-weighted.

SELECT
    fch.state_id                                        AS state,
    fch.season,
    COUNT(DISTINCT fch.hhid)                            AS sampled_households,
    ROUND(SUM(fch.harvest_qty_kg), 0)                  AS total_harvest_kg_sample,
    ROUND(AVG(CASE WHEN fch.harvest_qty_kg > 0
                   THEN fch.harvest_qty_kg END), 0)    AS avg_kg_per_record
FROM fact_crop_harvest fch
WHERE fch.crop_name_clean IS NOT NULL
  AND fch.harvest_qty_kg > 0
  AND fch.harvest_qty_outlier_flag = 0
  AND fch.state_id IS NOT NULL
GROUP BY fch.state_id, fch.season
ORDER BY total_harvest_kg_sample DESC;
