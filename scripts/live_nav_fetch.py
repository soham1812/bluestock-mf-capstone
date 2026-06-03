"""
live_nav_fetch.py
Bluestock Fintech MF Capstone - Day 1
Fetch live NAV data from mfapi.in for key mutual fund schemes
"""

import pandas as pd
import requests
import json
from pathlib import Path
from datetime import datetime

# ── Paths ──────────────────────────────────────────────────────────────────
RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"

# Key schemes to fetch: AMFI scheme code, scheme name
SCHEMES = {
    125497: "HDFC Top 100 Direct",
    119551: "SBI Bluechip Direct",
    120503: "ICICI Bluechip Direct",
    118632: "Nippon Large Cap Direct",
    119092: "Axis Bluechip Direct",
    120841: "Kotak Bluechip Direct",
}

API_BASE = "https://api.mfapi.in/mf"

def fetch_nav_for_scheme(scheme_code, scheme_name):
    """Fetch NAV data for a single scheme from mfapi.in."""
    url = f"{API_BASE}/{scheme_code}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        # Extract nav data
        nav_list = data.get("data", [])
        
        if nav_list:
            # Flatten nav data: take the most recent entries
            records = []
            for nav_entry in nav_list[:30]:  # Get last 30 days
                records.append({
                    "scheme_code": scheme_code,
                    "scheme_name": scheme_name,
                    "nav": float(nav_entry.get("nav", 0)),
                    "date": nav_entry.get("date", ""),
                })
            
            return pd.DataFrame(records)
        else:
            print(f"  [NO DATA] {scheme_name} (code: {scheme_code})")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"  [ERROR] Failed to fetch {scheme_name}: {str(e)}")
        return None
    except json.JSONDecodeError as e:
        print(f"  [ERROR] Invalid JSON response for {scheme_name}: {str(e)}")
        return None

def fetch_all_schemes():
    """Fetch NAV data for all schemes."""
    print("=" * 60)
    print("  LIVE NAV FETCH - mfapi.in")
    print("=" * 60)
    print(f"\nFetching NAV data for {len(SCHEMES)} schemes...\n")
    
    all_navs = []
    
    for scheme_code, scheme_name in SCHEMES.items():
        print(f"  Fetching: {scheme_name} ({scheme_code})...", end="")
        df = fetch_nav_for_scheme(scheme_code, scheme_name)
        
        if df is not None:
            all_navs.append(df)
            print(f" ✓ {len(df)} records")
        else:
            print(" ✗ Failed")
    
    if not all_navs:
        print("\n[ERROR] No data fetched. Check API availability.")
        return None
    
    # Combine all schemes
    combined_df = pd.concat(all_navs, ignore_index=True)
    
    return combined_df

def save_nav_data(df):
    """Save NAV data to CSV."""
    if df is None or df.empty:
        print("\n[ERROR] No data to save.")
        return None
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"live_nav_{timestamp}.csv"
    filepath = RAW_DIR / filename
    
    df.to_csv(filepath, index=False)
    print(f"\n✓ Saved: {filename}")
    print(f"  Shape: {df.shape[0]} rows x {df.shape[1]} cols")
    
    return filepath

def main():
    """Main execution."""
    combined_df = fetch_all_schemes()
    
    if combined_df is not None and not combined_df.empty:
        print(f"\nCombined NAV DataFrame:")
        print(f"  Rows: {combined_df.shape[0]}")
        print(f"  Cols: {combined_df.shape[1]}")
        print(f"\nSample data:")
        print(combined_df.head(5).to_string(index=False))
        
        filepath = save_nav_data(combined_df)
        
        return combined_df
    else:
        print("\n[ERROR] Failed to fetch NAV data.")
        return None

if __name__ == "__main__":
    df = main()
