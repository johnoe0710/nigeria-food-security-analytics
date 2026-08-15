import glob
import os
import re
import sqlite3
import pandas as pd

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)
STAGING_BASE = os.path.join(REPO_ROOT, "data", "02_cleaned_staging")
DB_BASE = os.path.join(REPO_ROOT, "database", "staging")

# Target domains cleaned via Excel Power Query
PQ_DOMAINS = ["03_market_prices", "04_trade_macro"]


def read_csv_with_fallback(file_path: str) -> pd.DataFrame:
    """Attempts to read a CSV file using multiple fallback encodings."""
    encodings = ["utf-8", "utf-8-sig", "cp1252", "latin1", "iso-8859-1"]

    for enc in encodings:
        try:
            return pd.read_csv(file_path, encoding=enc, low_memory=False)
        except UnicodeDecodeError:
            continue

    raise UnicodeDecodeError(
        f"Failed to decode '{file_path}' using encodings: {encodings}"
    )


def ingest_power_query_files():
    print("🔄 Ingesting Power Query Staged Files into SQLite Databases...\n")

    for domain in PQ_DOMAINS:
        staging_dir = os.path.join(STAGING_BASE, domain)
        db_name = f"{domain.split('_', 1)[1]}.db"
        db_path = os.path.join(DB_BASE, db_name)

        os.makedirs(DB_BASE, exist_ok=True)

        # Scan for CSV and XLSX files in staging
        staged_files = glob.glob(
            os.path.join(staging_dir, "*.csv")
        ) + glob.glob(os.path.join(staging_dir, "*.xlsx"))

        if not staged_files:
            print(
                f"⚠️ No files found in staging for domain '{domain}' at: {staging_dir}"
            )
            continue

        conn = sqlite3.connect(db_path)
        ingested_count = 0

        for file_path in staged_files:
            filename = os.path.basename(file_path)

            # Standardize table name using Regex to catch all dashes/special chars
            base_name = filename.replace("cleaned_", "")
            raw_name = os.path.splitext(base_name)[0].lower()
            table_name = re.sub(r"[^a-z0-9_]+", "_", raw_name).strip("_")

            try:
                if filename.endswith(".csv"):
                    df = read_csv_with_fallback(file_path)
                else:
                    df = pd.read_excel(file_path)

                # Standardize SQLite table column headers
                df.columns = (
                    df.columns.astype(str)
                    .str.strip()
                    .str.lower()
                    .str.replace(r"[^a-z0-9_]+", "_", regex=True)
                    .str.strip("_")
                )

                df.to_sql(table_name, conn, if_exists="replace", index=False)
                ingested_count += 1
                print(
                    f"  [LOADED] {filename} -> Table '{table_name}' in '{db_name}' ({len(df)} rows)"
                )

            except Exception as e:
                print(f"  [ERROR] Failed to ingest {filename}: {str(e)}")

        conn.close()
        print(
            f"✅ Domain '{domain}' complete. Loaded {ingested_count} tables into '{db_name}'.\n"
        )


if __name__ == "__main__":
    ingest_power_query_files()