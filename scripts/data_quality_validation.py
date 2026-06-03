"""
data_quality_validation.py
Bluestock Fintech MF Capstone - Day 1
Validate AMFI codes and data quality
"""

import pandas as pd
from pathlib import Path

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"

def main():
    df_master = pd.read_csv(RAW_DIR / "01_fund_master.csv")
    df_nav = pd.read_csv(RAW_DIR / "02_nav_history.csv")
    
    master_codes = set(df_master['amfi_code'].unique())
    nav_codes = set(df_nav['amfi_code'].unique())
    
    print("\n" + "=" * 70)
    print("  DATA QUALITY VALIDATION REPORT")
    print("=" * 70)
    
    print(f"\n📊 AMFI Code Coverage:")
    print(f"   Fund Master codes: {len(master_codes)}")
    print(f"   NAV History codes: {len(nav_codes)}")
    
    # Check for codes in master but not in nav
    missing_in_nav = master_codes - nav_codes
    if missing_in_nav:
        print(f"\n⚠️  CODES IN MASTER BUT NOT IN NAV ({len(missing_in_nav)}):")
        for code in sorted(missing_in_nav):
            scheme = df_master[df_master['amfi_code'] == code]['scheme_name'].values[0]
            print(f"   • {code} - {scheme}")
    else:
        print(f"\n✅ All master codes exist in NAV history!")
    
    # Check for codes in nav but not in master
    extra_in_nav = nav_codes - master_codes
    if extra_in_nav:
        print(f"\n⚠️  CODES IN NAV BUT NOT IN MASTER ({len(extra_in_nav)}):")
        print(f"   {sorted(extra_in_nav)}")
    else:
        print(f"\n✅ No orphaned NAV codes!")
    
    print(f"\n📈 Data Completeness:")
    print(f"   Fund Master: {df_master.isnull().sum().sum()} null values")
    print(f"   NAV History: {df_nav.isnull().sum().sum()} null values")
    
    print(f"\n📝 Data Quality Summary:")
    if len(missing_in_nav) == 0 and len(extra_in_nav) == 0 and df_master.isnull().sum().sum() == 0 and df_nav.isnull().sum().sum() == 0:
        print("   ✅ EXCELLENT - No data quality issues detected")
        print("   • All AMFI codes properly matched between datasets")
        print("   • No missing values")
        print("   • Ready for analysis")
    else:
        print("   ⚠️  Review required")
    
    print("\n" + "=" * 70)

if __name__ == "__main__":
    main()
