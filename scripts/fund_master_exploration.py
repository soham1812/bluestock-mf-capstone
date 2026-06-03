"""
fund_master_exploration.py
Bluestock Fintech MF Capstone - Day 1
Explore fund master structure and AMFI codes
"""

import pandas as pd
from pathlib import Path

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"

def main():
    df_master = pd.read_csv(RAW_DIR / "01_fund_master.csv")
    
    print("\n" + "=" * 70)
    print("  FUND MASTER EXPLORATION")
    print("=" * 70)
    
    print(f"\n📊 Basic Stats:")
    print(f"   Total schemes: {len(df_master)}")
    
    print(f"\n🏢 Fund Houses ({df_master['fund_house'].nunique()}):")
    for fh in sorted(df_master['fund_house'].unique()):
        count = len(df_master[df_master['fund_house'] == fh])
        print(f"   • {fh:30} — {count:2} schemes")
    
    print(f"\n📈 Categories ({df_master['category'].nunique()}):")
    for cat in sorted(df_master['category'].unique()):
        count = len(df_master[df_master['category'] == cat])
        print(f"   • {cat:15} — {count:2} schemes")
    
    print(f"\n🎯 Sub-Categories ({df_master['sub_category'].nunique()}):")
    for subcat in sorted(df_master['sub_category'].unique()):
        count = len(df_master[df_master['sub_category'] == subcat])
        print(f"   • {subcat:20} — {count:2} schemes")
    
    print(f"\n⚠️  Risk Grades ({df_master['risk_category'].nunique()}):")
    for risk in sorted(df_master['risk_category'].unique()):
        count = len(df_master[df_master['risk_category'] == risk])
        print(f"   • {risk:20} — {count:2} schemes")
    
    print(f"\n🔐 AMFI Scheme Codes (Sample):")
    print(f"   Range: {df_master['amfi_code'].min():6} → {df_master['amfi_code'].max():6}")
    print(f"   All numeric 6-digit codes")
    
    print("\n" + "=" * 70)

if __name__ == "__main__":
    main()
