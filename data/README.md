# Data

This project uses five interconnected datasets covering production, food balance, trade, food prices, welfare, and related food-security indicators.

## Why the Data Files Are Not Included

The public repository does not include the raw datasets, cleaned staging files, or the SQLite database.

The project documentation records approximately:

- Raw data: ~1 GB
- Cleaned staging data: ~1 GB
- SQLite database: ~309 MB

The exclusion is due to file size and licensing constraints. The original data sources retain their own licensing and access conditions.

## Data Sources

| Source | Dataset | Period | Main Use |
|---|---|---:|---|
| World Bank / NBS Nigeria | LSMS Wave 4 Survey | 2018–2019 | Household, plot, crop harvest, inputs, labour and livestock analysis |
| FAOSTAT | Crop Production & Food Balance | 2000–2023 | National production, food supply and availability trends |
| UN Comtrade | Bilateral Trade Data | 2010–2023 | Import values, commodity dependence and trade sourcing |
| NBS Nigeria | Retail Food Prices | 2017–2022 | State × commodity × month price analysis |
| World Bank WDI | Welfare Indicators | 2000–2023 | Undernourishment and population indicators |

## Access

The project README identifies the following source portals:

- World Bank Microdata: https://microdata.worldbank.org
- FAOSTAT: https://www.fao.org/faostat
- UN Comtrade: https://comtrade.un.org
- National Bureau of Statistics Nigeria: https://nigerianstat.gov.ng
- World Bank Data / WDI: https://data.worldbank.org

Before downloading or redistributing any source data, check the current terms of use and licensing conditions of the relevant provider.

## Data Pipeline

The project processes the source data through cleaning and staging before loading analytical tables into SQLite. The public `pipeline/` directory contains the relevant processing scripts.

The repository intentionally provides the processing logic rather than distributing the original datasets.

## Important Data Limitations

### UN Comtrade trade weight

The project found that `net_weight_kg` returned zero for all 3,997 Nigeria import records, while `trade_value_usd` was valid for those records. Trade value in USD was therefore used as the trade metric.

### LSMS survey scope

The LSMS analysis is based on a single 2018–2019 survey wave. It should not be interpreted as a year-by-year production time series.

### FAOSTAT processed products

The food balance data contains some processed products. These were filtered where necessary for crop-specific analysis.

### CPI base-year shifts

Nigeria CPI data uses changing base years across 1995–2023. Year-on-year direction is considered more reliable than direct absolute-level comparisons across distant years.

### Composite food-security score

The project's 0–100 composite score is an analytical construct developed for this project. It is not an official national or international food-security index.

## Reproducing the Data Layer

The exact source files used in the original analysis are not bundled with this repository. To reproduce the data layer, obtain the source datasets from their respective providers, place them according to the pipeline documentation, and run the relevant scripts in `pipeline/`.

The repository should therefore be treated as a **code, methodology, and analytical evidence package**, not as a redistribution of the original datasets.
