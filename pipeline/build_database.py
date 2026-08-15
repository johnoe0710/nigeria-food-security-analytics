import sqlite3
import pandas as pd
from pathlib import Path

# ── CONFIG ────────────────────────────────────────────────────────────────────
# Repository-relative paths. This script expects the cleaned staging files under
# data/02_cleaned_staging and writes the analytical SQLite database to database/.
SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
STAGING_BASE = REPO_ROOT / "data" / "02_cleaned_staging"
DB = REPO_ROOT / "database" / "nigeria_food_security.db"

# Ensure target database directory exists
DB.parent.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(DB)
conn.execute("PRAGMA foreign_keys = ON")
conn.execute("PRAGMA journal_mode = WAL")
print(f"Database connection established: {DB}")
print(f"Using Staging Base Path: {STAGING_BASE}\n")

# ── HELPERS ───────────────────────────────────────────────────────────────────
def load(rel_path: Path, **kw) -> pd.DataFrame:
    p = STAGING_BASE / rel_path
    
    # Fallback search if subfolders are situated directly under AgriData
    if not p.exists():
        raise FileNotFoundError(f"Source file not found at: {p}")
            
    df = pd.read_csv(p, low_memory=False, **kw)
    print(f"  Loaded {p.name}: {len(df):,} rows × {len(df.columns)} cols")
    return df

def save(df: pd.DataFrame, table: str, mode: str = "replace") -> None:
    df.to_sql(table, conn, if_exists=mode, index=False)
    n = conn.execute(f"SELECT COUNT(*) FROM [{table}]").fetchone()[0]
    print(f"  ✓ {table}: {n:,} rows saved")

# State name standardisation mapping
STATE_MAP = {
    'FCT':                        'FCT ABUJA',
    'FEDERAL CAPITAL TERRITORY': 'FCT ABUJA',
    'ABUJA':                      'FCT ABUJA',
    'AKWA-IBOM':                  'AKWA IBOM',
    'AKWAIBOM':                   'AKWA IBOM',
    'CROSS-RIVER':                'CROSS RIVER',
    'NASARAWA':                   'NASARAWA',
    'NASSARAWA':                  'NASARAWA',
}

def fix_states(df: pd.DataFrame, col: str) -> pd.DataFrame:
    if col in df.columns:
        df[col] = df[col].astype(str).str.strip().str.upper()
        df[col] = df[col].replace(STATE_MAP)
    return df

# ══════════════════════════════════════════════════════════════════════════════
# TABLE 1 — dim_crop_codes
# ══════════════════════════════════════════════════════════════════════════════
print("[1/13] Building dim_crop_codes...")
crop_codes = pd.DataFrame([
    # CEREALS
    (1010, 'Rice',                'Cereals'),
    (1020, 'Maize',               'Cereals'),
    (1030, 'Guinea Corn',         'Cereals'),
    (1040, 'Millet',              'Cereals'),
    (1050, 'Wheat',               'Cereals'),
    (1060, 'Barley',              'Cereals'),
    (1070, 'Oats',                'Cereals'),
    (1080, 'Sorghum',             'Cereals'),
    (1090, 'Fonio',               'Cereals'),
    (1093, 'Teff',                'Cereals'),
    (1100, 'Other Cereals',       'Cereals'),
    # LEGUMES
    (1110, 'Cowpeas',             'Legumes'),
    (1120, 'Groundnuts',          'Legumes'),
    (1121, 'Groundnuts Shelled', 'Legumes'),
    (1122, 'Groundnuts Unshelled','Legumes'),
    (1123, 'Groundnut Oil',       'Legumes'),
    (1124, 'Groundnut Cake',      'Legumes'),
    # ROOTS AND TUBERS
    (2010, 'Sweet Potato',        'Roots and Tubers'),
    (2020, 'Irish Potato',        'Roots and Tubers'),
    (2030, 'Cocoyam',             'Roots and Tubers'),
    (2040, 'Cassava',             'Roots and Tubers'),
    (2050, 'Tannia',              'Roots and Tubers'),
    (2060, 'Ginger',              'Roots and Tubers'),
    (2070, 'Garlic',              'Roots and Tubers'),
    (2071, 'Garlic (dried)',      'Roots and Tubers'),
    (2080, 'Onion',               'Vegetables'),
    (2090, 'Tomato',              'Vegetables'),
    (2100, 'Pepper',              'Vegetables'),
    (2120, 'Garden Egg',          'Vegetables'),
    (2130, 'Yam (White)',         'Roots and Tubers'),
    (2141, 'White Yam',           'Roots and Tubers'),
    (2142, 'Water Yam',           'Roots and Tubers'),
    (2150, 'Yellow Yam',          'Roots and Tubers'),
    (2160, 'Bitter Yam',          'Roots and Tubers'),
    (2170, 'Cassava (Bitter)',     'Roots and Tubers'),
    (2180, 'Plantain',            'Fruits'),
    (2181, 'Plantain (Ripe)',     'Fruits'),
    (2190, 'Banana',              'Fruits'),
    (2194, 'Cooking Banana',      'Fruits'),
    (2210, 'Mango',               'Fruits'),
    (2220, 'Orange',              'Fruits'),
    (2230, 'Pineapple',           'Fruits'),
    (2240, 'Pawpaw',              'Fruits'),
    (2250, 'Guava',               'Fruits'),
    (2260, 'Cassava (Sweet)',     'Roots and Tubers'),
    (2270, 'Cocoa',               'Stimulants'),
    (2280, 'Coffee',              'Stimulants'),
    (2290, 'Kola Nut',            'Stimulants'),
    # OIL CROPS
    (3010, 'Oil Palm',            'Oil Crops'),
    (3020, 'Groundnut Oil',       'Oil Crops'),
    (3030, 'Sesame Seed',         'Oil Crops'),
    (3040, 'Soybean',             'Legumes'),
    (3050, 'Sunflower',           'Oil Crops'),
    (3060, 'Cotton',              'Fibre Crops'),
    (3070, 'Sugarcane',           'Sugar Crops'),
    (3080, 'Rubber',              'Industrial Crops'),
    (3090, 'Kenaf',               'Fibre Crops'),
    (3100, 'Jute',                'Fibre Crops'),
    (3110, 'Sisal',               'Fibre Crops'),
    (3113, 'Agave',               'Fibre Crops'),
    (3120, 'Fluted Pumpkin',      'Vegetables'),
    (3130, 'Okra',                'Vegetables'),
    (3140, 'Garden Egg',          'Vegetables'),
    (3150, 'Bitter Leaf',         'Vegetables'),
    (3160, 'Melon',               'Vegetables'),
    (3170, 'Waterwatermelon',     'Fruits'),
    (3180, 'Cucumber',            'Vegetables'),
    (3190, 'Spinach',             'Vegetables'),
    (3200, 'Amaranth',            'Vegetables'),
    (3210, 'Locust Bean',         'Legumes'),
    (3220, 'Shea Nut',            'Oil Crops'),
    (3221, 'Shea Butter',         'Oil Crops'),
    (3222, 'Shea Oil',            'Oil Crops'),
    (3230, 'Benniseed',           'Oil Crops'),
    (3240, 'Bambara Nut',         'Legumes'),
    (3250, 'Pigeon Pea',          'Legumes'),
    (3260, 'Lima Bean',           'Legumes'),
    # Wave 5 specific codes
    (9001, 'Other Tree Crop 1',   'Other'),
    (9002, 'Other Tree Crop 2',   'Other'),
    (9003, 'Other Tree Crop 3',   'Other'),
    (9004, 'Other Tree Crop 4',   'Other'),
    (9006, 'Other Tree Crop 6',   'Other'),
    (9007, 'Other Tree Crop 7',   'Other'),
    (9008, 'Other Tree Crop 8',   'Other'),
    (9009, 'Other Tree Crop 9',   'Other'),
    (9011, 'Other Tree Crop 11',  'Other'),
    (9012, 'Other Tree Crop 12',  'Other'),
    (9996, 'Other Crop',          'Other'),
    (9998, 'Other Crops NEC',     'Other'),
    (9999, 'Unspecified',         'Other'),
], columns=['crop_code', 'crop_name', 'crop_category'])
save(crop_codes, 'dim_crop_codes')

# ══════════════════════════════════════════════════════════════════════════════
# TABLE 2 — dim_household
# ══════════════════════════════════════════════════════════════════════════════
print("\n[2/13] Building dim_household...")
geo = load(Path("01_spatial_dimensions") / "cleaned_NGA_HouseholdGeovars_Y4.csv")
geo = geo[['hhid','lat_dd_mod','lon_dd_mod','popdensity','anntot_avg',
           'dist_road2','dist_popcenter2','dist_market','dist_border2',
           'af_bio_1','af_bio_12','ssa_aez09','srtm_1k','ndvi_avg']].copy()

plots_ds = load(Path("02_farm_production") / "cleaned_10_Plots_drySeason.csv")
loc = (plots_ds[['hhid','zone_id','state_id','lga','sector','final_weight']]
       .drop_duplicates('hhid'))
loc['hhid'] = pd.to_numeric(loc['hhid'], errors='coerce').astype('Int64')
loc = fix_states(loc, 'state_id')

geo['hhid'] = pd.to_numeric(geo['hhid'], errors='coerce').astype('Int64')
dim_hh = loc.merge(geo, on='hhid', how='left')
save(dim_hh, 'dim_household')

# ══════════════════════════════════════════════════════════════════════════════
# TABLE 3 — dim_plot
# ══════════════════════════════════════════════════════════════════════════════
print("\n[3/13] Building dim_plot...")
plot_geo = load(Path("01_spatial_dimensions") / "cleaned_NGA_PlotGeovariables_Y4.csv")
plot_main = load(Path("02_farm_production") / "cleaned_3_Plot_mainSeason.csv")
plot_main = plot_main[['hhid','s02_plotroster__id','areaacresplot',
                        's02_q04','s02_q05','s02_q07',
                        'areaacresplot_outlier_flag']].copy()
plot_main.rename(columns={
    's02_plotroster__id': 'plotid',
    'areaacresplot':      'area_acres_main',
    's02_q04':            'soil_type',
    's02_q05':            'irrigation',
    's02_q07':            'ownership_type',
}, inplace=True)

plot_main['hhid'] = pd.to_numeric(plot_main['hhid'], errors='coerce').astype('Int64')
plot_geo['hhid']  = pd.to_numeric(plot_geo['hhid'], errors='coerce').astype('Int64')

dim_plot = plot_geo.merge(plot_main, on=['hhid','plotid'], how='outer')
save(dim_plot, 'dim_plot')

# ══════════════════════════════════════════════════════════════════════════════
# TABLE 4 — fact_crop_harvest
# ══════════════════════════════════════════════════════════════════════════════
print("\n[4/13] Building fact_crop_harvest...")
frames = []

# Main Season
ms_crops = load(Path("02_farm_production") / "cleaned_4_Crop_mainSeason.csv")
ms_crops = ms_crops[[
    'hhid','zone_id','state_id','lga','sector','final_weight',
    's02_plotroster__id','s03_croproster__id','s03_cropstype',
    'planted_area','harvest_qty','harvested_area',
    'planted_area_outlier_flag','harvest_qty_outlier_flag',
    'harvested_area_outlier_flag'
]].copy()
ms_crops.rename(columns={
    's02_plotroster__id': 'plotid',
    's03_croproster__id': 'crop_roster_id',
    's03_cropstype':      'crop_code',
    'planted_area':       'planted_area_acres',
    'harvest_qty':        'harvest_qty_kg',
    'harvested_area':     'harvested_area_acres',
}, inplace=True)
ms_crops['season'] = 'main'
ms_crops = fix_states(ms_crops, 'state_id')
frames.append(ms_crops)

# Dry Season
ds_crops = load(Path("02_farm_production") / "cleaned_11_Crops_drySeason.csv")
ds_crops = ds_crops[[
    'hhid','zone_id','state_id','lga','sector','final_weight',
    's02_plotroster_ds__id','s03_croproster_ds__id','s03_cropstype_ds',
    'total_harvest','yield','harvested_area',
    'total_harvest_outlier_flag','yield_outlier_flag','harvested_area_outlier_flag'
]].copy()
ds_crops.rename(columns={
    's02_plotroster_ds__id': 'plotid',
    's03_croproster_ds__id': 'crop_roster_id',
    's03_cropstype_ds':      'crop_code',
    'total_harvest':         'harvest_qty_kg',
    'harvested_area':        'harvested_area_acres',
    'total_harvest_outlier_flag': 'harvest_qty_outlier_flag',
}, inplace=True)
ds_crops['season'] = 'dry'
ds_crops['planted_area_acres'] = None
ds_crops['planted_area_outlier_flag'] = None
ds_crops = fix_states(ds_crops, 'state_id')
frames.append(ds_crops)

# Permanent Crops
perm = load(Path("02_farm_production") / "cleaned_6_Permanent_Crops.csv")
perm = perm[[
    'hhid','zone_id','state_id','lga','sector','final_weight',
    's02_plotroster__id','s02a_croproster__id','s03_cropstype',
    'planted_area','harvest_qty','yield',
    'planted_area_outlier_flag','harvest_qty_outlier_flag','yield_outlier_flag'
]].copy()
perm.rename(columns={
    's02_plotroster__id':   'plotid',
    's02a_croproster__id':  'crop_roster_id',
    's03_cropstype':        'crop_code',
    'planted_area':         'planted_area_acres',
    'harvest_qty':          'harvest_qty_kg',
}, inplace=True)
perm['season'] = 'permanent'
perm['harvested_area_acres'] = None
perm['harvested_area_outlier_flag'] = None
perm = fix_states(perm, 'state_id')
frames.append(perm)

harvest = pd.concat(frames, ignore_index=True, sort=False)
harvest['hhid']      = pd.to_numeric(harvest['hhid'], errors='coerce').astype('Int64')
harvest['crop_code'] = pd.to_numeric(harvest['crop_code'], errors='coerce')
save(harvest, 'fact_crop_harvest')

# ══════════════════════════════════════════════════════════════════════════════
# TABLE 5 — fact_harvest_quantities
# ══════════════════════════════════════════════════════════════════════════════
print("\n[5/13] Building fact_harvest_quantities...")
frames_h = []

ms_harv = load(Path("02_farm_production") / "cleaned_5_Harvest_mainSeason.csv")
ms_harv = ms_harv[[
    'hhid','zone_id','state_id','lga','sector','final_weight',
    's01b_harvestedcrops__id','s01b_q02','s01b_q03a','s01b_q06a',
    's01b_q07a','s01b_q08a','s01b_q09a','s01b_q12a','s01b_q12d'
]].copy()
ms_harv.rename(columns={
    's01b_harvestedcrops__id': 'crop_roster_id',
    's01b_q02':  'crop_name_text',
    's01b_q03a': 'harvest_qty_kg',
    's01b_q06a': 'qty_consumed_kg',
    's01b_q07a': 'qty_sold_kg',
    's01b_q08a': 'qty_stored_kg',
    's01b_q09a': 'qty_given_away_kg',
    's01b_q12a': 'harvest_value_naira',
    's01b_q12d': 'price_per_unit_naira',
}, inplace=True)
ms_harv['season'] = 'main'
ms_harv = fix_states(ms_harv, 'state_id')
frames_h.append(ms_harv)

ds_harv = load(Path("02_farm_production") / "cleaned_12_Harvest_drySeason.csv")
ds_harv = ds_harv[[
    'hhid','zone_id','state_id','lga','sector','final_weight',
    's01b_harvestedcrops_ds__id','s01b_q02_ds','s01b_q03a_ds','s01b_q06a_ds',
    's01b_q07a_ds','s01b_q08a_ds','s01b_q09a_ds','s01b_q12a_ds',
    's01b_q12d_ds','harvest_qty','harvest_qty_outlier_flag'
]].copy()
ds_harv.rename(columns={
    's01b_harvestedcrops_ds__id': 'crop_roster_id',
    's01b_q02_ds':  'crop_name_text',
    's01b_q03a_ds': 'harvest_qty_reported',
    's01b_q06a_ds': 'qty_consumed_kg',
    's01b_q07a_ds': 'qty_sold_kg',
    's01b_q08a_ds': 'qty_stored_kg',
    's01b_q09a_ds': 'qty_given_away_kg',
    's01b_q12a_ds': 'harvest_value_naira',
    's01b_q12d_ds': 'price_per_unit_naira',
    'harvest_qty':  'harvest_qty_kg',
}, inplace=True)
ds_harv['season'] = 'dry'
ds_harv = fix_states(ds_harv, 'state_id')
frames_h.append(ds_harv)

harv_qty = pd.concat(frames_h, ignore_index=True, sort=False)
harv_qty['hhid'] = pd.to_numeric(harv_qty['hhid'], errors='coerce').astype('Int64')
save(harv_qty, 'fact_harvest_quantities')

# ══════════════════════════════════════════════════════════════════════════════
# TABLE 6 — fact_inputs
# ══════════════════════════════════════════════════════════════════════════════
print("\n[6/13] Building fact_inputs...")
s_main = load(Path("02_farm_production") / "cleaned_8_Seed_use_mainSeason.csv")
s_main = s_main[['hhid','zone_id','state_id','lga','sector','final_weight',
                  's04_croproster__id','s04_cropstype',
                  's04_q04a','s04_q04b','s04_q05']].copy()
s_main.rename(columns={
    's04_croproster__id': 'crop_roster_id',
    's04_cropstype':      'crop_code',
    's04_q04a':           'quantity',
    's04_q04b':           'unit',
    's04_q05':            'cost_naira',
}, inplace=True)
s_main['input_type'] = 'seed'
s_main['season']     = 'main'

i_main = load(Path("02_farm_production") / "cleaned_9_Input_use_mainSeason.csv")
i_main = i_main[['hhid','zone_id','state_id','lga','sector','final_weight',
                  's03c_inputtype__id','s03c_q01']].copy()
i_main.rename(columns={
    's03c_inputtype__id': 'crop_roster_id',
    's03c_q01':           'quantity',
}, inplace=True)
i_main['input_type'] = 'fertiliser_or_chemical'
i_main['season']     = 'main'
i_main['unit']       = None
i_main['cost_naira'] = None
i_main['crop_code']  = None

s_dry = load(Path("02_farm_production") / "cleaned_13_Seed_use_drySeason.csv")
s_dry = s_dry[['hhid','zone_id','state_id','lga','sector','final_weight',
               's04_croproster_ds__id','s04_q04a_ds','s04_q04b_ds','s04_q05_ds']].copy()
s_dry.rename(columns={
    's04_croproster_ds__id': 'crop_roster_id',
    's04_q04a_ds':           'quantity',
    's04_q04b_ds':           'unit',
    's04_q05_ds':            'cost_naira',
}, inplace=True)
s_dry['input_type'] = 'seed'
s_dry['season']     = 'dry'
s_dry['crop_code']  = None

i_dry = load(Path("02_farm_production") / "cleaned_14_Input_use_drySeason.csv")
i_dry = i_dry[['hhid','zone_id','state_id','lga','sector','final_weight',
               's03c_inputtype_ds__id','s03c_q01_ds']].copy()
i_dry.rename(columns={
    's03c_inputtype_ds__id': 'crop_roster_id',
    's03c_q01_ds':           'quantity',
}, inplace=True)
i_dry['input_type'] = 'fertiliser_or_chemical'
i_dry['season']     = 'dry'
i_dry['unit']       = None
i_dry['cost_naira'] = None
i_dry['crop_code']  = None

# Standardise state names PRE-concat
for frame in [s_main, i_main, s_dry, i_dry]:
    fix_states(frame, 'state_id')

inputs = pd.concat([s_main, i_main, s_dry, i_dry], ignore_index=True, sort=False)
inputs['hhid'] = pd.to_numeric(inputs['hhid'], errors='coerce').astype('Int64')
save(inputs, 'fact_inputs')

# ══════════════════════════════════════════════════════════════════════════════
# TABLE 7 — fact_labour
# ══════════════════════════════════════════════════════════════════════════════
print("\n[7/13] Building fact_labour...")
lab = load(Path("02_farm_production") / "cleaned_20_Labor.csv")
lab.rename(columns={
    's09_workercategory__id': 'worker_category',
    's09_q01':  'labour_activity',
    's09_q02a': 'days_worked',
    's09_q03a': 'wage_naira_per_day',
    's09_q05':  'total_labour_cost_naira',
}, inplace=True)
lab['hhid'] = pd.to_numeric(lab['hhid'], errors='coerce').astype('Int64')
lab = fix_states(lab, 'state_id')
save(lab, 'fact_labour')

# ══════════════════════════════════════════════════════════════════════════════
# TABLE 8 — fact_livestock
# ══════════════════════════════════════════════════════════════════════════════
print("\n[8/13] Building fact_livestock...")
liv = load(Path("02_farm_production") / "cleaned_15_Livestock.csv")
liv = liv[['hhid','zone_id','state_id','lga','sector','final_weight',
           's04a_livestock__id','s04a_q02','s04a_q03','s04a_q03b',
           's04b_q01','s04b_q02','s04b_q03','s04b_q04',
           'stock_added','stock_subtracted','stock_net']].copy()
liv.rename(columns={
    's04a_livestock__id': 'livestock_type_id',
    's04a_q02':           'livestock_owned',
    's04a_q03':           'current_stock',
    's04a_q03b':          'stock_unit',
    's04b_q01':           'qty_born',
    's04b_q02':           'qty_bought',
    's04b_q03':           'qty_sold',
    's04b_q04':           'qty_slaughtered',
}, inplace=True)
liv['hhid'] = pd.to_numeric(liv['hhid'], errors='coerce').astype('Int64')
liv = fix_states(liv, 'state_id')
save(liv, 'fact_livestock')

# ══════════════════════════════════════════════════════════════════════════════
# TABLE 9 — fact_food_prices
# ══════════════════════════════════════════════════════════════════════════════
print("\n[9/13] Building fact_food_prices...")
state_cpi = load(Path("03_market_prices") / "cpi_state_level_clean.csv")
state_cpi.rename(columns={'state_name':'state','cpi_index':'price_value'}, inplace=True)
state_cpi['price_type'] = 'cpi_index'
state_cpi['commodity']  = state_cpi['cpi_category']
state_cpi = fix_states(state_cpi, 'state')

retail = load(Path("03_market_prices") / "SELECTED_FOOD_DECEMEBER_2022.csv")
retail.rename(columns={'ItemLabels':'commodity','price_ngn':'price_value'}, inplace=True)
retail['price_type']   = 'retail_ngn_per_kg'
retail['cpi_category'] = None
retail = fix_states(retail, 'state')

prices = pd.concat([state_cpi, retail], ignore_index=True, sort=False)
save(prices, 'fact_food_prices')

# ══════════════════════════════════════════════════════════════════════════════
# TABLE 10 — fact_cpi
# ══════════════════════════════════════════════════════════════════════════════
print("\n[10/13] Building fact_cpi...")
cpi = load(Path("03_market_prices") / "cpi_national_1995_2023_clean.csv")
save(cpi, 'fact_cpi')

# ══════════════════════════════════════════════════════════════════════════════
# TABLE 11 — fact_crop_production
# ══════════════════════════════════════════════════════════════════════════════
print("\n[11/13] Building fact_crop_production...")
prod = load(Path("04_trade_macro") / "crop_production_faostat_clean.csv")
save(prod, 'fact_crop_production')

# ══════════════════════════════════════════════════════════════════════════════
# TABLE 12 — fact_food_balance
# ══════════════════════════════════════════════════════════════════════════════
print("\n[12/13] Building fact_food_balance...")
fb = load(Path("04_trade_macro") / "Clean_Food_Balances_FAOSTAT_data_en_6-6-2026.csv")
save(fb, 'fact_food_balance')

# ══════════════════════════════════════════════════════════════════════════════
# TABLE 13 — fact_trade
# ══════════════════════════════════════════════════════════════════════════════
print("\n[13/13] Building fact_trade...")
search_path = STAGING_BASE / "04_trade_macro"

trade_files = list(search_path.glob("*omtrade*.csv"))
if trade_files:
    trade = pd.read_csv(trade_files[0], low_memory=False, encoding='latin-1')
    print(f"  Loaded {trade_files[0].name}: {len(trade):,} rows")
    save(trade, 'fact_trade')
else:
    print("  ⚠️ Warning: No UN Comtrade dataset found in 04_trade_macro. Skipping...")

# ── BONUS: WDI and Climate ────────────────────────────────────────────────────
print("\n[+] Loading stg_wdi_indicators...")
wdi = load(Path("04_trade_macro") / "P_Data_Extract_From_WDI_clean.csv")
save(wdi, 'stg_wdi_indicators')

print("\n[+] Loading stg_climate (unpivoting months)...")
clim = load(Path("05_climate_demographics") / "cleaned_POWER_Regional_Monthly_2000_2022.csv")
months = ['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec']
clim_long = clim.melt(
    id_vars=['parameter','year','lat','lon','ann'],
    value_vars=months, var_name='month', value_name='monthly_value'
)
save(clim_long, 'stg_climate')

# ── INTEGRITY CHECK ───────────────────────────────────────────────────────────
print("\n" + "="*55)
print("INTEGRITY CHECK")
print("="*55)
tables = [
    'dim_crop_codes','dim_household','dim_plot',
    'fact_crop_harvest','fact_harvest_quantities',
    'fact_inputs','fact_labour','fact_livestock',
    'fact_food_prices','fact_cpi',
    'fact_crop_production','fact_food_balance',
    'fact_trade','stg_wdi_indicators','stg_climate'
]
for t in tables:
    try:
        n = conn.execute(f"SELECT COUNT(*) FROM [{t}]").fetchone()[0]
        print(f"  {t:35s} {n:>10,} rows")
    except sqlite3.OperationalError:
        print(f"  {t:35s} [MISSING/SKIPPED]")

conn.close()
print(f"\n✓ Complete. Database: {DB}")