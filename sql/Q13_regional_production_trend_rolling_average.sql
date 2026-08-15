-- Q13 — Regional production trend with rolling average
-- Research Questions 1 and 5: Regional trends in food production.
-- 5-year rolling average separates the underlying trend from weather-driven shocks.

WITH annual_national AS (
    SELECT
        year,
        crop_category,
        SUM(production_tonnes)                          AS annual_production
    FROM fact_crop_production
    WHERE production_tonnes IS NOT NULL
      AND imputation_flag = 0
    GROUP BY year, crop_category
)
SELECT
    year,
    crop_category,
    ROUND(annual_production / 1000000.0, 2)            AS production_mt,
    ROUND(AVG(annual_production / 1000000.0)
              OVER (PARTITION BY crop_category
                    ORDER BY year
                    ROWS BETWEEN 4 PRECEDING
                             AND CURRENT ROW), 2)      AS rolling_5yr_avg_mt,
    ROUND(100.0 * (annual_production -
          LAG(annual_production, 5)
              OVER (PARTITION BY crop_category
                    ORDER BY year)) /
          NULLIF(LAG(annual_production, 5)
              OVER (PARTITION BY crop_category
                    ORDER BY year), 0), 1)             AS five_yr_growth_pct
FROM annual_national
ORDER BY crop_category, year;
