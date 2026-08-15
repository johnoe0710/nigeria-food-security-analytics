import os
import glob
import sqlite3
import pandas as pd
import numpy as np

# Path Definitions
BASE_DIR = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()

# Adjust base directory if running from within data_pipeline
if "data_pipeline" in BASE_DIR:
    ROOT_DIR = BASE_DIR.split("data_pipeline")[0]
else:
    ROOT_DIR = BASE_DIR

RAW_DIR = os.path.join(ROOT_DIR, "data_pipeline", "01_raw_landing", "02_farm_production")
STAGING_DIR = os.path.join(ROOT_DIR, "data_pipeline", "02_cleaned_staging", "02_farm_production")
DB_PATH = os.path.join(ROOT_DIR, "data_pipeline", "03_sqlite_db", "farm_production.db")

def clean_dataframe(df: pd.DataFrame, filename: str) -> pd.DataFrame:
    """
    Standard cleaning routine per table:
    1. Standardize column names (snake_case, lower, strip spaces)
    2. Remove duplicate rows
    3. Strip whitespace from string columns
    4. Replace standard missing indicators with NaN
    5. Flag extreme outliers in numeric quantity/yield columns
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
    
    # 3. Clean string columns & handle missing indicators
    missing_placeholders = ["", "none", "null", "n/a", "na", ".", "missing"]
    for col in df.select_dtypes(include=["object", "string"]):
        df[col] = df[col].astype(str).str.strip()
        df[col] = df[col].replace(missing_placeholders, np.nan)
    
    # 4. Handle numeric columns & outlier detection for quantity/yield
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        # If column relates to harvest, area, quantity, or yield, flag extreme outliers
        if any(keyword in col for keyword in ["harv", "qty", "quantity", "yield", "area", "kg"]):
            valid_vals = df[col].dropna()
            if len(valid_vals) > 0:
                q1 = valid_vals.quantile(0.25)
                q3 = valid_vals.quantile(0.75)
                iqr = q3 - q1
                upper_bound = q3 + (3 * iqr)  # Extreme outlier threshold
                
                # Flag extreme values in a dedicated column rather than destroying raw data
                flag_col = f"{col}_outlier_flag"
                df[flag_col] = np.where(df[col] > upper_bound, True, False)
                
    return df


def process_farm_production_domain():
    print("🌾 Starting Cleaning Pipeline for Domain: 02_farm_production...\n")
    
    # Ensure staging and database directories exist
    os.makedirs(STAGING_DIR, exist_ok=True)
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    
    # Connect to SQLite DB
    conn = sqlite3.connect(DB_PATH)
    
    # Locate all raw CSV files in domain landing folder
    raw_files = glob.glob(os.path.join(RAW_DIR, "*.csv"))
    
    if not raw_files:
        print(f"⚠️ No CSV files found in target folder: {RAW_DIR}")
        print("   Ensure files are landed in 'data_pipeline/01_raw_landing/02_farm_production/'.")
        return

    processed_count = 0
    summary_report = []

    for file_path in raw_files:
        filename = os.path.basename(file_path)
        table_name = os.path.splitext(filename)[0].lower()
        
        try:
            # Read Raw CSV
            df_raw = pd.read_csv(file_path, low_memory=False)
            initial_rows, initial_cols = df_raw.shape
            
            # Clean DataFrame
            df_clean = clean_dataframe(df_raw, filename)
            final_rows, final_cols = df_clean.shape
            
            # 1. Export Cleaned File to Silver Staging
            staged_path = os.path.join(STAGING_DIR, f"cleaned_{filename}")
            df_clean.to_csv(staged_path, index=False)
            
            # 2. Export Cleaned File to SQLite Database
            df_clean.to_sql(table_name, conn, if_exists="replace", index=False)
            
            processed_count += 1
            summary_report.append({
                "Table": table_name,
                "Raw Rows": initial_rows,
                "Clean Rows": final_rows,
                "Columns": final_cols,
                "Status": "✅ Staged & Ingested"
            })
            print(f"  [PROCESSED] {filename} -> Staged as 'cleaned_{filename}' & loaded to DB table '{table_name}'")
            
        except Exception as e:
            print(f"  [ERROR] Failed to process {filename}: {str(e)}")
            summary_report.append({
                "Table": table_name,
                "Raw Rows": 0,
                "Clean Rows": 0,
                "Columns": 0,
                "Status": f"❌ Error: {str(e)}"
            })

    conn.close()
    
    # Print Pipeline Execution Summary
    print("\n" + "="*70)
    print(f"📊 PIPELINE EXECUTION SUMMARY (Processed {processed_count}/{len(raw_files)} files)")
    print("="*70)
    summary_df = pd.DataFrame(summary_report)
    print(summary_df.to_string(index=False))
    print("="*70)
    print(f"📁 Staged CSVs: {STAGING_DIR}")
    print(f"🗄️ SQLite Database: {DB_PATH}\n")

if __name__ == "__main__":
    process_farm_production_domain()