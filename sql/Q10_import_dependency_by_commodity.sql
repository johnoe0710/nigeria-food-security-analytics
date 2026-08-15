-- Q10 — Import dependency by commodity
-- Research Questions 3 and 4: Which commodities depend on imports?
-- import_dependency = imports / (production + imports)

SELECT
    item_name                                           AS commodity,
    year,
    ROUND(MAX(CASE WHEN metric_element LIKE '%Production%'
                   THEN value END), 0)                 AS production_t,
    ROUND(MAX(CASE WHEN metric_element LIKE '%Import%'
                        AND metric_element NOT LIKE '%Export%'
                   THEN value END), 0)                 AS imports_t,
    ROUND(MAX(CASE WHEN metric_element LIKE '%Food supply%'
                        AND unit LIKE '%kcal%'
                   THEN value END), 1)                 AS food_supply_kcal,
    ROUND(
        MAX(CASE WHEN metric_element LIKE '%Import%'
                      AND metric_element NOT LIKE '%Export%'
                 THEN value END) /
        NULLIF(
            MAX(CASE WHEN metric_element LIKE '%Production%'
                     THEN value END) +
            MAX(CASE WHEN metric_element LIKE '%Import%'
                          AND metric_element NOT LIKE '%Export%'
                     THEN value END)
        , 0) * 100
    , 1)                                               AS import_dependency_pct
FROM fact_food_balance
WHERE year >= 2010
  AND item_name IS NOT NULL
GROUP BY item_name, year
HAVING production_t IS NOT NULL
    OR imports_t IS NOT NULL
ORDER BY import_dependency_pct DESC, year DESC
LIMIT 40;
