# SQL Analytics

This directory contains the 17 analytical SQL queries used in the Nigeria food-security analytics project.

The SQL files are preserved from the project query set. They are named Q01–Q17 to match the project's analytical sequence.

## Query Map

| Query | Analytical question |
|---|---|
| Q01 | State household coverage |
| Q02 | Crop dominance by state |
| Q03 | Weighted production by state and season |
| Q04 | Top crops by household adoption |
| Q05 | National production trend — FAOSTAT |
| Q06 | Top crops by national production |
| Q07 | Crop yield trajectory over time |
| Q08 | Growing vs declining crop classification |
| Q09 | Food supply vs minimum requirement |
| Q10 | Import dependency by commodity |
| Q11 | Top imported commodities by value |
| Q12 | Import partner-country analysis |
| Q13 | Regional production trend with rolling average |
| Q14 | Yield gap: survey vs FAOSTAT benchmark |
| Q15 | Input-use intensity by state |
| Q16 | Import-dependency trend direction |
| Q17 | Composite food-security score |

## Analytical Techniques

The query set demonstrates:

- aggregation and grouped analysis;
- common table expressions (CTEs);
- conditional aggregation;
- window functions;
- `LAG`;
- rolling averages;
- ranking and cumulative shares;
- benchmark comparisons;
- derived indicators;
- classification logic;
- multi-table joins.

## Database Dependency

The queries expect the analytical SQLite schema documented elsewhere in this repository. They reference tables including:

- `fact_crop_harvest`
- `fact_crop_production`
- `fact_food_balance`
- `fact_trade`
- `fact_inputs`
- `stg_wdi_indicators`

The SQLite database itself is not included in the public repository.

## Important Interpretation Notes

### Q03

The query comments explicitly state that the figures are sample-level rather than population-weighted because there is no join to `dim_household`.

### Q11 and Q16

These queries include `net_weight_kg`. The project audit found that the UN Comtrade `net_weight_kg` field was zero for all 3,997 Nigerian import records examined. Therefore, trade value in USD is the more reliable metric for interpreting import magnitude in this project. The original SQL is preserved rather than silently altered.

### Q14

The yield-gap analysis compares survey-level state/crop yields with FAOSTAT national crop benchmarks. It applies a minimum sample-household threshold of 10.

### Q17

The composite food-security score is a project-specific analytical construct on a 0–100 scale. It is not an official national or international food-security index.

## Reproduction

To execute these queries, a compatible SQLite database must first be created and populated using the project's documented data pipeline. Because the source datasets and database binary are not distributed in this repository, complete reproduction requires obtaining the permitted source data and following the pipeline documentation.
