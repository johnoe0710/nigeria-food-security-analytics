# Data Pipeline

This directory contains the public Python components of the project's data-engineering workflow.

## Workflow

```text
Source data
   ↓
Cleaning & standardisation
   ↓
02_cleaned_staging
   ↓
SQLite database construction
   ↓
SQL analytical queries
   ↓
Power BI
```

## Repository paths

The public scripts use repository-relative paths:

```text
data/
├── 01_raw_landing/
└── 02_cleaned_staging/

database/
├── staging/
└── nigeria_food_security.db

documentation/
```

The source datasets and database binary are intentionally excluded from the public repository.

## Scripts

- `clean_01_spatial_dimensions.py` — cleans spatial-dimension source files.
- `clean_02_farm_production.py` — cleans farm-production source files, including duplicate handling, missing-value normalisation, and outlier flagging.
- `clean_05_climate_demographics.py` — cleans climate/demographic data and handles NASA POWER header metadata.
- `ingest_power_query_outputs.py` — loads Power Query staging outputs into domain SQLite staging databases.
- `build_database.py` — constructs the project's documented 15-table analytical SQLite database from cleaned staging data.
- `inspect_staging_datasets.py` — inventories staged CSV files and their column structures.

The analytical SQL layer is maintained separately in `sql/` as Q01–Q17.

## Reproducibility note

Because the original datasets are not distributed with this repository, the pipeline cannot be executed end-to-end without first obtaining the permitted source data and recreating the expected staging structure.
