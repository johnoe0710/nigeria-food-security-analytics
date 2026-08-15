import os
import glob
import pandas as pd

# Repository-relative path resolution
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)
STAGING_DIR = os.path.join(REPO_ROOT, "data", "02_cleaned_staging")
REPORT_OUTPUT = os.path.join(REPO_ROOT, "documentation", "staging_datasets_mapping_report.txt")

os.makedirs(os.path.dirname(REPORT_OUTPUT), exist_ok=True)

def read_headers_safe(file_path):
    """Reads only the top header row of a CSV safely across encodings."""
    for encoding in ['utf-8', 'latin1', 'iso-8859-1', 'cp1252', 'utf-8-sig']:
        try:
            df = pd.read_csv(file_path, nrows=1, encoding=encoding)
            return list(df.columns)
        except Exception:
            continue
    return None

def generate_staging_mapping():
    if not STAGING_DIR:
        print(f"❌ Error: Could not locate '02_cleaned_staging' folder from current directory ({CURRENT_DIR}).")
        return

    print(f"🔍 Scanning Directory: {STAGING_DIR}\n")

    csv_files = sorted(glob.glob(os.path.join(STAGING_DIR, "**", "*.csv"), recursive=True))
    
    if not csv_files:
        print("⚠️ No CSV files found in the specified staging directory.")
        return

    lines = []
    lines.append("=========================================================================")
    lines.append("        DATA PIPELINE: CLEANED DATASETS & COLUMN MAPPING LAYOUT")
    lines.append("=========================================================================")
    lines.append(f"📁 Root Staging Directory: {STAGING_DIR}")
    lines.append(f"📊 Total Cleaned Datasets Found: {len(csv_files)}\n")

    for idx, file_path in enumerate(csv_files, 1):
        rel_path = os.path.relpath(file_path, CURRENT_DIR)
        headers = read_headers_safe(file_path)
        
        lines.append(f"-------------------------------------------------------------------------")
        lines.append(f"Dataset #{idx}: {os.path.basename(file_path)}")
        lines.append(f"📂 Relative Path: {rel_path}")
        
        if headers:
            lines.append(f"📋 Total Columns: {len(headers)}")
            lines.append(f"🏷️  Column List: {', '.join(headers)}")
        else:
            lines.append("⚠️  Column List: Could not parse CSV headers.")
        lines.append("")

    report_text = "\n".join(lines)
    
    # Print to Terminal
    print(report_text)
    
    # Save Report to File
    with open(REPORT_OUTPUT, "w", encoding="utf-8") as f:
        f.write(report_text)
        
    print(f"\n🎉 SUCCESS! Mapping report saved to: {REPORT_OUTPUT}")

if __name__ == "__main__":
    generate_staging_mapping()