# Methodology

## 1. Project Objective

This project investigates regional contributions to food security in Nigeria and examines how production, trade, prices, and welfare indicators interact.

The central analytical question is:

> What are the regional contributions to food security in Nigeria, and what structural factors drive food-security outcomes across production, trade, and welfare dimensions?

## 2. Data Sources

Five major data domains were integrated:

- Nigeria LSMS Wave 4 household/agricultural survey data
- FAOSTAT crop production and food-balance data
- UN Comtrade bilateral trade data
- Nigeria retail food-price data
- World Bank World Development Indicators (WDI)

The datasets cover different periods. Results therefore retain their source-specific time coverage rather than treating every indicator as one uniform time series.

## 3. Data Engineering Workflow

The project follows:

1. Source and catalogue datasets.
2. Audit file structures, fields, missingness, duplicates, and data types.
3. Clean and standardise datasets.
4. Stage cleaned outputs as CSV files.
5. Load the staged data into SQLite.
6. Run the analytical SQL query set.
7. Prepare analytical outputs for Power BI.
8. Build the seven-page dashboard.
9. Develop the executive analytical narrative.

The public `pipeline/` directory contains the selected Python data-engineering components. The `sql/` directory contains the 17 analytical queries.

## 4. Data Cleaning and Standardisation

Key transformations include:

- column-name standardisation;
- geographic/state-name standardisation;
- missing-value handling;
- duplicate handling where appropriate;
- outlier flagging;
- crop identifier standardisation across survey seasons;
- source-specific date/year normalisation;
- conversion of source-specific structures into analysis-ready tables.

The LSMS crop data required particular attention because crop identifiers differed between survey seasons. A cleaned crop identifier was introduced to support consistent crop-level analysis.

## 5. Database Design

SQLite is the relational analytical layer.

The documented analytical database contains 15 tables:

### Dimensions
- `dim_crop_codes`
- `dim_household`
- `dim_plot`

### Fact tables
- `fact_crop_harvest`
- `fact_harvest_quantities`
- `fact_inputs`
- `fact_labour`
- `fact_livestock`
- `fact_food_prices`
- `fact_cpi`
- `fact_crop_production`
- `fact_food_balance`
- `fact_trade`

### Staging tables
- `stg_wdi_indicators`
- `stg_climate`

The database supports analysis across household/plot production, national production, food balance, trade, prices, and welfare indicators.

## 6. Analytical SQL Layer

The project contains 17 analytical questions covering:

- household crop coverage and adoption;
- state and regional production;
- national production trends;
- crop yield trajectories;
- import dependency;
- trade sourcing;
- food prices and inflation;
- food-supply requirements;
- yield gaps;
- input-use intensity;
- import-dependency direction;
- composite food-security scoring.

The queries use aggregation, joins, CTEs, conditional logic, window functions, rolling averages, ranking, benchmark comparisons, and derived indicators.

## 7. Power BI Layer

Power BI is used for interactive exploration and communication.

The dashboard contains seven pages:

1. National Overview
2. Regional Production Analysis
3. Crop Analysis
4. Import Dependence
5. Trade Sourcing
6. Food Prices & Access
7. Food Security Summary

## 8. Composite Food-Security Score

The project-specific composite score is a 0–100 analytical index built from **three pillars**:

| Pillar | Weight | Metric |
|---|---:|---|
| Availability | 40 points | Caloric availability relative to the 2,100 kcal/capita/day reference minimum |
| Self-Sufficiency | 30 points | Annual food import exposure measured by import value |
| Welfare | 30 points | Undernourishment prevalence |

Higher scores represent stronger performance under the project's scoring rules.

This is a **project-specific analytical construct**, not an official Nigerian or international food-security index.

## 9. Important Methodological Limitations

### UN Comtrade weight field

The `net_weight_kg` field returned zero for all 3,997 Nigerian import records examined. Trade value in USD was therefore used as the primary import-magnitude metric in the project's composite analysis.

### LSMS survey scope

The LSMS analysis is based on the 2018–2019 survey wave and should not be interpreted as a continuous annual production series.

### Production versus yield

Growth in national production should not automatically be interpreted as productivity growth. The project compares production and yield trajectories separately.

### CPI base-year changes

Nigeria CPI data uses different base-year regimes across the historical period. Year-on-year direction is therefore more appropriate for interpretation than direct comparison of absolute index levels across distant base-year regimes.

### Composite score

The 0–100 food-security score is a project-specific scoring model. Its results should be interpreted as an analytical indicator within this project rather than an official benchmark.

## 10. Interpretation Principle

The project distinguishes observed relationships from causal claims.

For example, the simultaneous increase in national production and undernourishment is treated as an analytical food-security paradox and as a reason to examine access, prices, trade exposure, and welfare conditions. It is not presented as proof that any single factor caused the change in undernourishment.
