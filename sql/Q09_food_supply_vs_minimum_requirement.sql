-- Q09 — Food supply vs minimum requirement
-- Research Question 3: What food supply deficits exist nationally?
-- FAO minimum requirement benchmark: 2,100 kcal per capita per day.

SELECT
    year,
    ROUND(SUM(CASE WHEN metric_element LIKE '%Food supply%'
                        AND unit LIKE '%kcal%'
                   THEN value ELSE 0 END), 0)           AS kcal_per_capita_day,
    ROUND(SUM(CASE WHEN metric_element LIKE '%Protein%'
                   THEN value ELSE 0 END), 1)           AS protein_g_per_capita,
    2100                                                AS fao_minimum_kcal,
    ROUND(SUM(CASE WHEN metric_element LIKE '%Food supply%'
                        AND unit LIKE '%kcal%'
                   THEN value ELSE 0 END) / 2100.0
          * 100, 1)                                     AS pct_of_minimum,
    CASE
        WHEN SUM(CASE WHEN metric_element LIKE '%Food supply%'
                           AND unit LIKE '%kcal%'
                      THEN value ELSE 0 END) >= 2100
        THEN 'ABOVE MINIMUM'
        ELSE 'BELOW MINIMUM'
    END                                                 AS availability_status
FROM fact_food_balance
WHERE year IS NOT NULL
GROUP BY year
HAVING kcal_per_capita_day > 0
ORDER BY year;
