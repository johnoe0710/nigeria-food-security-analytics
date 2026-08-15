-- Q01 — State and zone household coverage (baseline / data verification)
-- How many households per state, and what survey weight do they represent?

-- Setup: indexes to keep joins fast across the survey-based queries (Q01–Q04, Q14, Q15)
CREATE INDEX IF NOT EXISTS idx_fch_hhid
    ON fact_crop_harvest(hhid);

CREATE INDEX IF NOT EXISTS idx_fch_crop
    ON fact_crop_harvest(crop_name_clean);

CREATE INDEX IF NOT EXISTS idx_fch_state
    ON fact_crop_harvest(state_id);

CREATE INDEX IF NOT EXISTS idx_dh_hhid
    ON dim_household(hhid);

CREATE INDEX IF NOT EXISTS idx_dh_state
    ON dim_household(state_id);

SELECT
    state_id                                AS state,
    COUNT(DISTINCT hhid)                    AS household_count,
    ROUND(AVG(final_weight), 1)             AS avg_survey_weight,
    ROUND(SUM(final_weight), 0)             AS total_weight_represents
FROM dim_household
WHERE state_id IS NOT NULL
GROUP BY state_id
ORDER BY household_count DESC;
