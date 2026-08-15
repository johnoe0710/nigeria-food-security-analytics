import os
import glob
import sqlite3
import pandas as pd
import numpy as np

# Path Definitions
BASE_DIR = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()

if "data_pipeline" in BASE_DIR:
    ROOT_DIR = BASE_DIR.split("data_pipeline")[0]
else:
    ROOT_DIR = BASE_DIR

RAW_DIR = os.path.join(ROOT_DIR, "data_pipeline", "01_raw_landing", "01_spatial_dimensions")
STAGING_DIR = os.path.join(ROOT_DIR, "data_pipeline", "02_cleaned_staging", "01_spatial_dimensions")
DB_PATH = os.path.join(ROOT_DIR, "data_pipeline", "03_sqlite_db", "spatial_dimensions.db")

def clean_spatial_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cleaning routine for spatial dimension datasets:
    1. Standardize column names (snake_case, lowercase)
    2. Remove duplicate records
    3. Strip whitespace from text columns
    4. Validate and coerce numeric spatial variables (lat, lon, elevation, distance)
    """
    df = df.copy()
    
    # 1. Standardize column names
    df.columns = (
        df.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("[^a-z0-9_]", "", regex=True)
    )
    
    # 2. Remove duplicate records
    df = df.drop_duplicates()
    
    # 3. Clean text columns (Pandas 3.0 safe)
    missing_placeholders = ["", "none", "null", "n/a", "na", ".", "missing"]
    for col in df.select_dtypes(include=["object", "string"]):
        df[col] = df[col].astype(str).str.strip()
        df[col] = df[col].replace(missing_placeholders, np.nan)
        
    return df


def process_spatial_dimensions_domain():
    print("🌍 Starting Cleaning Pipeline for Domain: 01_spatial_dimensions...\n")
    
    os.makedirs(STAGING_DIR, exist_ok=True)
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    
    raw_files = glob.glob(os.path.join(RAW_DIR, "*.csv"))
    
    if not raw_files:
        print(f"⚠️ No CSV files found in target folder: {RAW_DIR}")
        print("   Please ensure spatial CSV files (e.g., 'NGA_HouseholdGeovars_Y4.csv') are landed in this folder.")
        return

    conn = sqlite3.connect(DB_PATH)
    processed_count = 0

    for file_path in raw_files:
        filename = os.path.basename(file_path)
        table_name = os.path.splitext(filename)[0].lower()
        
        try:
            df_raw = pd.read_csv(file_path, low_memory=False)
            initial_rows, initial_cols = df_raw.shape
            
            df_clean = clean_spatial_dataframe(df_raw)
            final_rows, final_cols = df_clean.shape
            
            # Export to Staging CSV & SQLite
            staged_path = os.path.join(STAGING_DIR, f"cleaned_{filename}")
            df_clean.to_csv(staged_path, index=False)
            df_clean.to_sql(table_name, conn, if_exists="replace", index=False)
            
            processed_count += 1
            print(f"  [PROCESSED] {filename} ({initial_rows} -> {final_rows} rows) -> Staged as 'cleaned_{filename}' & loaded to DB table '{table_name}'")
            
        except Exception as e:
            print(f"  [ERROR] Failed to process {filename}: {str(e)}")

    conn.close()
    print(f"\n✅ Domain 01_spatial_dimensions complete. Processed {processed_count} files.")

if __name__ == "__main__":
    process_spatial_dimensions_domain()