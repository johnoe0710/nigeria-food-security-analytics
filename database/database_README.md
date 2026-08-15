# Database

The project uses SQLite as its relational analytical database.

## Database file

The SQLite database is **not included in the public repository**.

The original project records a database of approximately 309 MB. The public repository therefore provides the database-construction code, analytical SQL, schema documentation, and methodology rather than distributing the database binary.

## Documented 15-table schema

### Dimension tables

```text
dim_crop_codes
dim_household
dim_plot
```

### Fact tables

```text
fact_crop_harvest
fact_harvest_quantities
fact_inputs
fact_labour
fact_livestock
fact_food_prices
fact_cpi
fact_crop_production
fact_food_balance
fact_trade
```

### Staging tables

```text
stg_wdi_indicators
stg_climate
```

## Key table sizes

The project documentation records approximately:

| Table | Approx. rows |
|---|---:|
| `fact_crop_harvest` | 615,000 |
| `fact_inputs` | 797,000 |
| `fact_labour` | 621,000 |
| `fact_harvest_quantities` | 352,000 |
| `fact_livestock` | 316,000 |

These are project-recorded working-database figures and are not claims about the current public repository, which intentionally excludes the database file.

## Database construction

The public `pipeline/build_database.py` script constructs the documented analytical database from the cleaned staging datasets.

The public SQL layer then queries tables such as:

- `dim_household`
- `fact_crop_harvest`
- `fact_crop_production`
- `fact_food_balance`
- `fact_trade`
- `fact_inputs`
- `stg_wdi_indicators`

## Reproduction

To reproduce the database:

1. Obtain the permitted source datasets.
2. Recreate the expected `data/02_cleaned_staging/` structure.
3. Run the relevant cleaning/staging scripts.
4. Run `pipeline/build_database.py`.
5. Execute the analytical SQL files in `sql/`.

Because the source datasets and database binary are not distributed, complete reproduction depends on obtaining the original data and satisfying the source providers' access and licensing requirements.

## Important distinction

The project also contains an experimental star-schema script in the original working files. It is **not part of the public repository build path** because the project's 17 analytical queries and documented 15-table database use the 15-table analytical schema described above.
