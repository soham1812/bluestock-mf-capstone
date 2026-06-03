"""
data_ingestion.py
Bluestock Fintech MF Capstone - Day 1
Load all 10 CSV datasets, inspect shape/dtypes/head, note anomalies
"""

import pandas as pd
from pathlib import Path

# ── Paths ──────────────────────────────────────────────────────────────────
RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"

DATASETS = {
    "fund_master":           "01_fund_master.csv",
    "nav_history":           "02_nav_history.csv",
    "aum_by_fund_house":     "03_aum_by_fund_house.csv",
    "monthly_sip_inflows":   "04_monthly_sip_inflows.csv",
    "category_inflows":      "05_category_inflows.csv",
    "industry_folio_count":  "06_industry_folio_count.csv",
    "scheme_performance":    "07_scheme_performance.csv",
    "investor_transactions": "08_investor_transactions.csv",
    "portfolio_holdings":    "09_portfolio_holdings.csv",
    "benchmark_indices":     "10_benchmark_indices.csv",
}

def load_all_datasets():
    """Load all CSVs into a dictionary of DataFrames."""
    dfs = {}
    for name, filename in DATASETS.items():
        filepath = RAW_DIR / filename
        if not filepath.exists():
            print(f"  [NOT FOUND] {filename}")
            continue
        df = pd.read_csv(filepath)
        dfs[name] = df
        print(f"  [OK] Loaded {filename} — {df.shape[0]:,} rows x {df.shape[1]} cols")
    return dfs

def inspect_dataset(name, df):
    """Print shape, dtypes, head, null counts, and anomaly flags."""
    print("\n" + "=" * 60)
    print(f"  DATASET: {name.upper()}  |  {df.shape[0]:,} rows x {df.shape[1]} cols")
    print("=" * 60)

    print("\n-- Column dtypes --")
    print(df.dtypes.to_string())

    print("\n-- First 3 rows --")
    print(df.head(3).to_string(index=False))

    print("\n-- Null counts (non-zero only) --")
    nulls = df.isnull().sum()
    nulls = nulls[nulls > 0]
    print(nulls.to_string() if not nulls.empty else "  No nulls found")

    print("\n-- Anomaly checks --")
    anomalies = []

    dup_count = df.duplicated().sum()
    if dup_count > 0:
        anomalies.append(f"  [WARNING] {dup_count} duplicate rows found")

    if "nav" in df.columns:
        neg_nav = (df["nav"] <= 0).sum()
        if neg_nav > 0:
            anomalies.append(f"  [WARNING] {neg_nav} rows with NAV <= 0")

    if "amount_inr" in df.columns:
        neg_amt = (df["amount_inr"] <= 0).sum()
        if neg_amt > 0:
            anomalies.append(f"  [WARNING] {neg_amt} rows with amount <= 0")

    if "expense_ratio_pct" in df.columns:
        out_of_range = (
            (df["expense_ratio_pct"] < 0.1) |
            (df["expense_ratio_pct"] > 2.5)
        ).sum()
        if out_of_range > 0:
            anomalies.append(f"  [WARNING] {out_of_range} expense ratios outside 0.1-2.5%")

    if anomalies:
        for a in anomalies:
            print(a)
    else:
        print("  No anomalies detected")

def print_summary(dfs):
    """Print a final summary table of all datasets."""
    print("\n" + "=" * 60)
    print("  FINAL SUMMARY TABLE")
    print("=" * 60)
    summary_data = {
        "Dataset": list(dfs.keys()),
        "Rows":    [df.shape[0] for df in dfs.values()],
        "Columns": [df.shape[1] for df in dfs.values()],
        "Nulls":   [df.isnull().sum().sum() for df in dfs.values()],
        "Dupes":   [df.duplicated().sum() for df in dfs.values()],
    }
    summary = pd.DataFrame(summary_data)
    print(summary.to_string(index=False))
    print("\nData ingestion complete!")

def main():
    print("=" * 60)
    print("  BLUESTOCK FINTECH - Day 1: Data Ingestion")
    print("=" * 60)
    print(f"\nLooking for files in: {RAW_DIR}\n")

    dfs = load_all_datasets()
    print(f"\nSuccessfully loaded {len(dfs)}/10 datasets")

    for name, df in dfs.items():
        inspect_dataset(name, df)

    print_summary(dfs)
    return dfs

if __name__ == "__main__":
    dfs = main()