import os
import glob
import sqlite3
import pandas as pd
import numpy as np

BASE_DIR = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()

if "data_pipeline" in BASE_DIR:
    ROOT_DIR = BASE_DIR.split("data_pipeline")[0]
else:
    ROOT_DIR = BASE_DIR

RAW_DIR = os.path.join(ROOT_DIR, "data_pipeline", "01_raw_landing", "05_climate_demographics")
STAGING_DIR = os.path.join(ROOT_DIR, "data_pipeline", "02_cleaned_staging", "05_climate_demographics")
DB_PATH = os.path.join(ROOT_DIR, "data_pipeline", "03_sqlite_db", "climate_demographics.db")

def clean_climate_demographics_dataframe(df: pd.DataFrame) -> pd.DataFrame:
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
    
    # 3. Handle string columns & missing indicators (Pandas 3.0 safe)
    missing_placeholders = ["", "none", "null", "n/a", "na", ".", "missing", "-999", "-999.0"]
    for col in df.select_dtypes(include=["object", "string"]):
        df[col] = df[col].astype(str).str.strip()
        df[col] = df[col].replace(missing_placeholders, np.nan)
        
    return df

def read_nasa_power_csv(file_path: str) -> pd.DataFrame:
    """Detects header start line for NASA POWER datasets and reads correctly."""
    skip_lines = 0
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        for idx, line in enumerate(f):
            # NASA POWER tables usually start the actual data header after metadata lines
            if line.startswith("YEAR") or "PARAMETER" in line or "YEAR,JAN" in line.upper():
                skip_lines = idx
                break
            # Fallback if line starts with header section end indicator
            if "-HEADER-" in line:
                skip_lines = idx + 1
                
    return pd.read_csv(file_path, skiprows=skip_lines, low_memory=False)

def process_climate_demographics_domain():
    print("🌧️ Starting Cleaning Pipeline for Domain: 05_climate_demographics...\n")
    
    os.makedirs(STAGING_DIR, exist_ok=True)
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    
    raw_files = glob.glob(os.path.join(RAW_DIR, "*.csv")) + glob.glob(os.path.join(RAW_DIR, "*.xlsx"))
    
    if not raw_files:
        print(f"⚠️ No raw data files found in target folder: {RAW_DIR}")
        return

    conn = sqlite3.connect(DB_PATH)
    processed_count = 0

    for file_path in raw_files:
        filename = os.path.basename(file_path)
        # Prevent double-prefixing if filename already has 'cleaned_'
        base_name = filename.replace("cleaned_", "")
        table_name = os.path.splitext(base_name)[0].lower().replace(" ", "_")
        
        try:
            if filename.endswith(".csv"):
                if "POWER" in filename.upper():
                    df_raw = read_nasa_power_csv(file_path)
                else:
                    df_raw = pd.read_csv(file_path, low_memory=False)
            else:
                df_raw = pd.read_excel(file_path)
                
            initial_rows, initial_cols = df_raw.shape
            df_clean = clean_climate_demographics_dataframe(df_raw)
            final_rows, final_cols = df_clean.shape
            
            # Export Staged CSV & SQLite
            staged_path = os.path.join(STAGING_DIR, f"cleaned_{os.path.splitext(base_name)[0]}.csv")
            df_clean.to_csv(staged_path, index=False)
            df_clean.to_sql(table_name, conn, if_exists="replace", index=False)
            
            processed_count += 1
            print(f"  [PROCESSED] {filename} ({initial_rows} -> {final_rows} rows) -> Staged as '{os.path.basename(staged_path)}' & loaded to DB table '{table_name}'")
            
        except Exception as e:
            print(f"  [ERROR] Failed to process {filename}: {str(e)}")

    conn.close()
    print(f"\n✅ Domain 05_climate_demographics pipeline finished. Processed {processed_count}/{len(raw_files)} files.")

if __name__ == "__main__":
    process_climate_demographics_domain()