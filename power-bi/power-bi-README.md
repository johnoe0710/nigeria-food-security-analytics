# Power BI Dashboard

## Overview

This Power BI dashboard provides a multi-dimensional analysis of Nigeria's food system, covering national production, regional production, crop patterns, food imports, trade partners, food prices, and food security indicators.

The dashboard contains seven analytical pages:

1. **National Overview** — High-level indicators of national food production, food security, caloric availability, imports, and undernourishment.
2. **Regional Production Analysis** — State-level harvest volumes, crop adoption, and regional production contributions.
3. **Crop Analysis** — Production trends, yield trajectories, and crop growth/decline classification.
4. **Import Dependence** — Food import values, commodity dependence, and food-supply balance.
5. **Trade Sourcing** — Import partner countries, import concentration, and partner-country trends.
6. **Food Prices and Access** — Retail food prices by state and commodity, including the food Consumer Price Index trend.
7. **Food Security Summary** — Food-security pillar scores and the composite food-security score over time.

## Dashboard Evidence

The `screenshots/` directory contains presentation-ready screenshots of all seven dashboard pages.

## Data Sources

The dashboard integrates data from sources identified in the project documentation, including:

- FAOSTAT
- National Bureau of Statistics (NBS), Nigeria
- UN Comtrade
- World Bank World Development Indicators (WDI)
- Nigeria LSMS Wave 4

## Scope

The analytical period varies by dataset and indicator. The dashboard pages primarily cover periods within **2000–2023**, with some indicators beginning earlier or using narrower source-specific periods.

## Tools

- Microsoft Power BI
- Power Query
- SQL / SQLite
- Python
- Excel

## Repository Note

The Power BI source file (`.pbix`) is maintained separately until it has been reviewed for publication readiness, including local file paths, external dependencies, credentials, and other environment-specific information.
