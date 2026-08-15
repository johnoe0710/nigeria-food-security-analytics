# Regional Contributions to Food Security in Nigeria

**Data Analytics Portfolio Project**

An end-to-end agricultural and food-security analytics project examining how production, regional patterns, trade exposure, food prices, and welfare indicators interact in Nigeria.

## Research Question

> **What are the regional contributions to food security in Nigeria, and what structural factors drive food-security outcomes across production, trade, and welfare dimensions?**

## Project Overview

The project integrates five major data domains:

- Nigeria LSMS Wave 4 household/agricultural survey data
- FAOSTAT crop production and food-balance data
- UN Comtrade bilateral trade data
- Nigeria retail food-price data
- World Bank World Development Indicators

The analytical workflow is:

```text
Source Data
    ↓
Cleaning & Standardisation
    ↓
Cleaned Staging
    ↓
15-Table SQLite Database
    ↓
17 Analytical SQL Queries
    ↓
Power BI Dashboard
    ↓
Executive Reporting
```

## Key Findings

| Indicator | Project finding |
|---|---|
| Composite Food Security Score | 77.2 / 100 average, 2010–2023 |
| National crop production | +45%, from 160 MT in 2010 to 232 MT in 2022 |
| Caloric supply | 2,520 kcal/capita/day in 2022 |
| Food import bill | USD 9.57 billion in 2022 |
| Undernourishment | 18.7% in 2022; 19.9% latest WDI estimate used for 2023 |
| Leading crop by household adoption | Maize, over 69,000 survey households |
| Leading state in survey harvest volume | Kano, approximately 22 million kg |

### The food-security paradox

The project observes a divergence between rising aggregate crop production and worsening undernourishment indicators. Production increased by approximately 45% between 2010 and 2022 while undernourishment increased from 10.4% in 2010 to 18.7% in 2022.

The project interprets this divergence as evidence that food security cannot be assessed from aggregate production alone. Access, prices, trade exposure, distribution, and welfare conditions also require attention.

This is a descriptive analytical finding, **not a causal estimate**.

## Dashboard

The Power BI dashboard contains seven pages:

1. **National Overview**
2. **Regional Production Analysis**
3. **Crop Analysis**
4. **Import Dependence**
5. **Trade Sourcing**
6. **Food Prices & Access**
7. **Food Security Summary**

Dashboard screenshots are available in [`power-bi/screenshots/`](power-bi/screenshots/).

## Repository Structure

```text
nigeria-food-security-analytics/
│
├── data/
│   └── README.md
│
├── database/
│   └── README.md
│
├── documentation/
│   ├── methodology.md
│   ├── data_dictionary.md
│   ├── executive_summary.md
│   └── repository_audit.md
│
├── pipeline/
│   ├── README.md
│   ├── build_database.py
│   ├── clean_01_spatial_dimensions.py
│   ├── clean_02_farm_production.py
│   ├── clean_05_climate_demographics.py
│   ├── ingest_power_query_outputs.py
│   └── inspect_staging_datasets.py
│
├── power-bi/
│   ├── README.md
│   └── screenshots/
│       ├── 01_national_overview.png
│       ├── 02_regional_production_analysis.png
│       ├── 03_crop_analysis.png
│       ├── 04_import_dependence.png
│       ├── 05_trade_sourcing.png
│       ├── 06_food_prices_and_access.png
│       └── 07_food_security_summary.png
│
└── sql/
    ├── README.md
    └── Q01–Q17 analytical SQL files
```

## Database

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

The SQLite database itself is **not included** because the working database is large and the underlying data is subject to source-provider access and licensing conditions.

## SQL Analytics

The project contains 17 analytical queries covering:

- household crop coverage and adoption;
- state and regional production;
- national production trends;
- crop yield trajectories;
- food supply versus minimum requirements;
- import dependency;
- trade sourcing;
- food prices and inflation;
- regional production trends;
- yield gaps;
- input-use intensity;
- import-dependency direction;
- composite food-security scoring.

## Composite Food-Security Score

The project-specific 0–100 score uses three pillars:

| Pillar | Weight |
|---|---:|
| Availability | 40 points |
| Self-Sufficiency | 30 points |
| Welfare | 30 points |

The score is an analytical construct created for this project. It is **not an official national or international food-security index**.

## Data Limitations

- UN Comtrade `net_weight_kg` was zero for all 3,997 Nigerian import records examined; trade value was therefore used as the primary import-magnitude metric.
- LSMS evidence comes from the 2018–2019 survey wave and should not be interpreted as a continuous annual production series.
- Different datasets cover different periods.
- CPI base-year changes limit direct comparison of absolute index levels across distant base-year regimes.
- The composite score is project-specific and should not be treated as an official benchmark.
- The analysis is primarily descriptive; observed relationships should not automatically be interpreted as causal effects.

## Tools

- Python
- Excel / Power Query
- SQLite / DB Browser for SQLite
- SQL
- Microsoft Power BI
- DAX

## Reproducibility

The public repository contains the processing code, SQL, documentation, and dashboard evidence.

The original raw and cleaned datasets are not bundled with the repository. Reproducing the full analytical database therefore requires obtaining the permitted source data and recreating the documented staging structure.

## Project Documentation

- [Methodology](documentation/methodology.md)
- [Data Dictionary](documentation/data_dictionary.md)
- [Executive Summary](documentation/executive_summary.md)
- [Data](data/README.md)
- [Database](database/README.md)
- [SQL Analytics](sql/README.md)
- [Power BI Dashboard](power-bi/README.md)

## Author

**John O. Ezekiel**  
Agricultural & Environmental Engineering | Data Analytics

This project demonstrates data engineering, relational database design, analytical SQL, Power BI/DAX, data storytelling, and evidence-based interpretation within an agricultural and food-systems context.

## Data and Licensing

The underlying datasets remain subject to the terms and licensing conditions of their respective providers. This repository does not redistribute the original dataset collection or database binary.
