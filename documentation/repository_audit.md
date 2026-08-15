# Stage 9 Repository Audit

## Status

The repository assembly was **not internally consistent at the first audit pass**. Three important issues were identified and corrected before GitHub publication.

## 1. Critical — database architecture mismatch

The previously assembled public pipeline included `build_star_schema.py` and a `run_sql_analytics.py` implementation based on a separate star-schema design (`dim_state`, `dim_crop`, `dim_time`, `dim_commodity`, `dim_country`, etc.).

However, the actual Q01–Q17 SQL files reference the project's documented 15-table schema, including:

- `dim_household`
- `dim_crop_codes`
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
- `stg_wdi_indicators`
- `stg_climate`

Therefore, the star-schema build path would not have been compatible with the SQL layer.

### Correction

The public pipeline has been revised to use the actual `build_database.py` architecture that constructs the documented 15-table database.

`build_star_schema.py`, the incompatible `run_sql_analytics.py`, and the star-schema-oriented dictionary generator are excluded from the public pipeline.

## 2. Critical — composite-score definition mismatch

An earlier public methodology draft described the composite score as four pillars.

The actual project SQL defines **three pillars**:

- Availability — 40 points
- Self-Sufficiency — 30 points
- Welfare — 30 points

### Correction

The public methodology has been corrected to match the actual project SQL.

## 3. Root README was outdated

The original root README described the old working-directory structure, including:

- `AgriData/`
- the old database filename/location
- old SQL naming
- the incompatible star-schema narrative

### Correction

A new root README should be used for the public repository. It will describe the curated GitHub structure rather than reproducing the original working directory.

## 4. Public repository scope

The following remain intentionally excluded:

- raw datasets;
- cleaned CSV collections;
- SQLite database binary;
- `__pycache__/`;
- local project configuration;
- experimental/alternate database-build scripts;
- environment-specific artifacts.

## 5. What is now coherent

The intended public architecture is:

```text
Data Sources
    ↓
Cleaning / Staging
    ↓
15-table SQLite analytical database
    ↓
17 SQL analytical queries
    ↓
Power BI seven-page dashboard
    ↓
Executive Summary
```

This matches the actual project artifacts more closely than the earlier star-schema packaging.

## 6. Publication decision

The repository is **not yet ready to publish** until the corrected pipeline package and corrected documentation replace the earlier versions.

After replacement, the next task is the final root README and GitHub publication setup.
