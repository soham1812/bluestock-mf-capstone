"""
fund_master_exploration.py
Bluestock Fintech MF Capstone - Day 1
Explore fund_master structure and AMFI scheme codes
"""

import pandas as pd
from pathlib import Path

# ── Paths ──────────────────────────────────────────────────────────────────
RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"

def load_fund_master():
    """Load fund_master dataset."""
    filepath = RAW_DIR / "01_fund_master.csv"
    return pd.read_csv(filepath)

def load_nav_history():
    """Load nav_history dataset."""
    filepath = RAW_DIR / "02_nav_history.csv"
    return pd.read_csv(filepath)

def explore_fund_master(df_fm):
    """Explore fund_master dataset structure."""
    print("=" * 70)
    print("  FUND MASTER EXPLORATION")
    print("=" * 70)
    
    print(f"\nDataset Shape: {df_fm.shape[0]} rows x {df_fm.shape[1]} columns")
    
    # Fund Houses
    print("\n" + "-" * 70)
    print("UNIQUE FUND HOUSES:")
    print("-" * 70)
    fund_houses = df_fm['fund_house'].unique()
    print(f"Total: {len(fund_houses)} fund houses")
    for house in sorted(fund_houses):
        count = (df_fm['fund_house'] == house).sum()
        print(f"  • {house}: {count} schemes")
    
    # Categories
    print("\n" + "-" * 70)
    print("UNIQUE CATEGORIES:")
    print("-" * 70)
    categories = df_fm['category'].unique()
    print(f"Total: {len(categories)} categories")
    for cat in sorted(categories):
        count = (df_fm['category'] == cat).sum()
        print(f"  • {cat}: {count} schemes")
    
    # Sub-Categories
    print("\n" + "-" * 70)
    print("UNIQUE SUB-CATEGORIES:")
    print("-" * 70)
    subcats = df_fm['sub_category'].unique()
    print(f"Total: {len(subcats)} sub-categories")
    for subcat in sorted(subcats):
        count = (df_fm['sub_category'] == subcat).sum()
        print(f"  • {subcat}: {count} schemes")
    
    # Risk Categories
    print("\n" + "-" * 70)
    print("RISK CATEGORIES:")
    print("-" * 70)
    risk_cats = df_fm['risk_category'].unique()
    print(f"Total: {len(risk_cats)} risk categories")
    for risk in sorted(risk_cats):
        count = (df_fm['risk_category'] == risk).sum()
        print(f"  • {risk}: {count} schemes")
    
    # AMFI Code structure
    print("\n" + "-" * 70)
    print("AMFI SCHEME CODE ANALYSIS:")
    print("-" * 70)
    print(f"Total AMFI codes: {df_fm['amfi_code'].nunique()}")
    print(f"Range: {df_fm['amfi_code'].min()} - {df_fm['amfi_code'].max()}")
    print(f"All codes unique: {df_fm['amfi_code'].duplicated().sum() == 0}")
    print("\nAMFI codes are 6-digit numeric identifiers assigned by AMFI")
    print("Structure: No fixed structure, but each code is unique to a scheme")
    
    return {
        'fund_houses': fund_houses,
        'categories': categories,
        'subcategories': subcats,
        'risk_categories': risk_cats,
    }

def validate_amfi_codes(df_fm, df_nav):
    """Validate AMFI codes across datasets."""
    print("\n" + "=" * 70)
    print("  AMFI CODE VALIDATION")
    print("=" * 70)
    
    fm_codes = set(df_fm['amfi_code'].unique())
    nav_codes = set(df_nav['amfi_code'].unique())
    
    print(f"\nFund Master: {len(fm_codes)} unique AMFI codes")
    print(f"NAV History: {len(nav_codes)} unique AMFI codes")
    
    # Codes in Fund Master but not in NAV History
    missing_in_nav = fm_codes - nav_codes
    if missing_in_nav:
        print(f"\n[WARNING] {len(missing_in_nav)} AMFI codes in Fund Master but NOT in NAV History:")
        for code in sorted(missing_in_nav):
            scheme_name = df_fm[df_fm['amfi_code'] == code]['scheme_name'].values[0]
            print(f"  • {code}: {scheme_name}")
    else:
        print("\n✓ All Fund Master codes present in NAV History")
    
    # Codes in NAV History but not in Fund Master
    extra_in_nav = nav_codes - fm_codes
    if extra_in_nav:
        print(f"\n[INFO] {len(extra_in_nav)} AMFI codes in NAV History but NOT in Fund Master:")
        print(f"  Codes: {sorted(extra_in_nav)[:5]}{'...' if len(extra_in_nav) > 5 else ''}")
    else:
        print("\n✓ No extra codes in NAV History")
    
    # Data quality summary
    print("\n" + "=" * 70)
    print("  DATA QUALITY SUMMARY")
    print("=" * 70)
    print(f"\n✓ Fund Master:")
    print(f"  - {df_fm.shape[0]} schemes loaded")
    print(f"  - {df_fm['amfi_code'].isnull().sum()} null AMFI codes")
    print(f"  - {df_fm.isnull().sum().sum()} total null values")
    print(f"  - {df_fm.duplicated().sum()} duplicate rows")
    
    print(f"\n✓ NAV History:")
    print(f"  - {df_nav.shape[0]:,} NAV records loaded")
    print(f"  - {len(nav_codes)} unique schemes")
    print(f"  - {df_nav['amfi_code'].isnull().sum()} null AMFI codes")
    print(f"  - {df_nav.isnull().sum().sum()} total null values")
    print(f"  - {df_nav.duplicated().sum()} duplicate rows")
    
    coverage = len(fm_codes & nav_codes) / len(fm_codes) * 100
    print(f"\n✓ Coverage: {coverage:.1f}% of Fund Master schemes have NAV history")
    
    return {
        'fm_codes': fm_codes,
        'nav_codes': nav_codes,
        'missing_in_nav': missing_in_nav,
        'extra_in_nav': extra_in_nav,
    }

def main():
    print("\nLoading datasets...")
    df_fm = load_fund_master()
    df_nav = load_nav_history()
    
    # Explore
    explore_fund_master(df_fm)
    
    # Validate
    validation_results = validate_amfi_codes(df_fm, df_nav)
    
    print("\n" + "=" * 70)
    print("  EXPLORATION COMPLETE")
    print("=" * 70 + "\n")
    
    return validation_results

if __name__ == "__main__":
    results = main()
