"""
live_nav_fetch.py
Bluestock Fintech MF Capstone - Day 1
Fetch live NAV from mfapi.in for 6 key schemes
"""

import requests
import pandas as pd
import json
from pathlib import Path
from datetime import datetime

# ── Paths ──────────────────────────────────────────────────────────────────
RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

# ── Key Schemes to Fetch ────────────────────────────────────────────────────
SCHEMES = {
    "HDFC Top 100 Direct": 125497,
    "SBI Bluechip": 119551,
    "ICICI Bluechip": 120503,
    "Nippon Large Cap": 118632,
    "Axis Bluechip": 119092,
    "Kotak Bluechip": 120841,
}

BASE_URL = "https://api.mfapi.in/mf"

def fetch_nav(scheme_code):
    """Fetch NAV data from mfapi.in for a given scheme code."""
    try:
        url = f"{BASE_URL}/{scheme_code}"
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        return resp.json()
    except Exception as e:
        print(f"  ⚠️  Error fetching {scheme_code}: {e}")
        return None

def parse_and_save_nav(scheme_name, scheme_code, data):
    """Parse JSON response and save as CSV."""
    if not data or "data" not in data:
        print(f"  ⚠️  Invalid response for {scheme_name}")
        return False
    
    nav_list = data.get("data", [])
    if not nav_list:
        print(f"  ⚠️  No NAV data for {scheme_name}")
        return False
    
    df = pd.DataFrame(nav_list)
    df['date'] = pd.to_datetime(df['date'], format='%d-%m-%Y', errors='coerce')
    df['nav'] = pd.to_numeric(df['nav'], errors='coerce')
    df['scheme_code'] = scheme_code
    df['scheme_name'] = scheme_name
    
    filename = RAW_DIR / f"live_nav_{scheme_code}_{scheme_name.replace(' ', '_')}.csv"
    df.to_csv(filename, index=False)
    print(f"  ✓ {scheme_name:20} ({scheme_code}) → {len(df):4} NAV records saved")
    return True

def main():
    print("\n" + "=" * 70)
    print("  FETCHING LIVE NAV FROM mfapi.in")
    print("=" * 70 + "\n")
    
    success_count = 0
    for scheme_name, scheme_code in SCHEMES.items():
        data = fetch_nav(scheme_code)
        if parse_and_save_nav(scheme_name, scheme_code, data):
            success_count += 1
    
    print(f"\n✓ Successfully fetched {success_count}/{len(SCHEMES)} schemes\n")

if __name__ == "__main__":
    main()
