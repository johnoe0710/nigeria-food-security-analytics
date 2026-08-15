# Analytical Data Dictionary

This document provides the public-facing analytical dictionary for the project. The original working project contains a much larger file-level dictionary covering the cleaned staging datasets. That exhaustive working dictionary is not reproduced here because the public repository does not redistribute the underlying data files.

## Core Analytical Entities

| Entity | Purpose |
|---|---|
| `dim_state` | Standardised Nigerian state and geopolitical-zone reference |
| `dim_crop` | Standardised crop reference used for crop-level analysis |
| `dim_time` | Year/time reference for analytical joins |
| `dim_commodity` | Commodity reference for food-balance and trade analysis |
| `dim_country` | Country reference for bilateral trade analysis |
| `fact_crop_harvest` | Household/plot crop harvest observations |
| `fact_harvest_quantities` | Harvest quantity measures |
| `fact_inputs` | Agricultural input observations |
| `fact_labour` | Agricultural labour observations |
| `fact_livestock` | Livestock observations |
| `fact_crop_production` | National crop production time series |
| `fact_food_balance` | Food supply and availability indicators |
| `fact_trade` | Bilateral food-import records |
| `fact_food_prices` | State/commodity food-price observations |
| `fact_cpi` | Consumer Price Index observations |
| `stg_wdi_indicators` | World Bank welfare indicators |
| `stg_climate` | Climate/staging indicators used by the pipeline |

## Common Geographic Fields

| Field | Meaning |
|---|---|
| `state` | Nigerian state or FCT label after standardisation |
| `zone` | Nigerian geopolitical zone |
| `lga` | Local Government Area where available |
| `country` | Country name for international trade records |

## Production Fields

| Field | Meaning |
|---|---|
| `crop` / `crop_name_clean` | Standardised crop identifier/name |
| `production_tonnes` | Production quantity expressed in tonnes |
| `yield_tonnes_ha` | Derived production/yield metric where applicable |
| `harvest_quantity` | Reported or derived harvest quantity |
| `area_harvested_ha` | Harvested area in hectares where available |

## Trade Fields

| Field | Meaning |
|---|---|
| `commodity` | Imported food commodity |
| `partner_country` | Country supplying the import |
| `trade_value_usd` | Import trade value in US dollars |
| `net_weight_kg` | Reported trade weight; subject to the documented Comtrade limitation |

## Food-Supply and Welfare Fields

| Field | Meaning |
|---|---|
| `food_supply_kcal_capita_day` | Food-energy availability per person per day |
| `undernourishment_pct` | Share of population classified as undernourished |
| `population` | Population estimate used in relevant calculations |
| `cpi_index` | Consumer Price Index measure |
| `food_security_score` | Project-specific composite score on a 0–100 scale |

## Data Quality and Standardisation Notes

The project standardised inconsistent state names, crop identifiers, field names, and source-specific structures before analytical use.

The original data dictionary contains many cleaned CSV-level records and inferred keys. Those file-level records are intentionally not presented as database-level primary keys unless the analytical model explicitly establishes the relationship.

## Interpretation

Field definitions should always be interpreted together with the methodology documentation and the source provider's metadata. A field being present in a source dataset does not automatically make it comparable across all other datasets.
