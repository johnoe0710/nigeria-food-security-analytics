-- Q15 — Input use intensity by state
-- Business Question 1: Which states use the most agricultural inputs?
-- Higher input use correlates with higher yields — cross-checks the Q14 yield gap findings.

SELECT
    state_id,
    input_type,
    COUNT(DISTINCT hhid)                                AS households_using,
    COUNT(*)                                            AS total_input_records,
    ROUND(AVG(CASE WHEN quantity > 0
                   THEN quantity END), 2)               AS avg_quantity_per_use,
    ROUND(SUM(CASE WHEN cost_naira > 0
                   THEN cost_naira END), 0)             AS total_seed_cost_naira,
    ROUND(AVG(CASE WHEN cost_naira > 0
                   THEN cost_naira END), 0)             AS avg_seed_cost_per_hh
FROM fact_inputs
WHERE state_id IS NOT NULL
  AND input_type IS NOT NULL
GROUP BY state_id, input_type
ORDER BY state_id, households_using DESC;
