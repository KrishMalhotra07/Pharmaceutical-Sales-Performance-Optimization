#!/usr/bin/env python3
import numpy as np
import pandas as pd
from pathlib import Path
from datetime import datetime
np.random.seed(42)

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

# Regions and doctors
regions = pd.DataFrame({
    "region_id": [f"R{i:02d}" for i in range(1, 11)],
    "region_name": [f"Region {i}" for i in range(1, 10+1)],
    "population_k": np.random.randint(200, 1500, 10),
    "affluence_index": np.random.uniform(0.3, 1.0, 10).round(2)
})
regions.to_csv(RAW / "regions.csv", index=False)

doctors = []
for rid in regions["region_id"]:
    n = np.random.randint(30, 120)
    for i in range(n):
        doctors.append({
            "doctor_id": f"D_{rid}_{i:03d}",
            "region_id": rid,
            "specialty": np.random.choice(["Cardio","Onco","Neuro","General"], p=[0.25,0.25,0.2,0.3]),
            "tier": np.random.choice([1,2,3], p=[0.2,0.5,0.3])
        })
doctors = pd.DataFrame(doctors)
doctors.to_csv(RAW / "doctors.csv", index=False)

# Months
months = pd.date_range("2023-01-01", "2024-12-01", freq="MS")
# Marketing spend and rep visits per region-month
records = []
for rid, pop, aff in zip(regions["region_id"], regions["population_k"], regions["affluence_index"]):
    base = 50 + 0.05*pop + 30*aff
    for d in months:
        season = 1.0 + 0.15*np.sin(2*np.pi*(d.month/12))
        spend = np.random.uniform(20_000, 120_000)
        visits = np.random.randint(80, 300)
        competitor = np.random.uniform(0.1, 0.6)  # competitor share
        noise = np.random.normal(0, 10)
        sales = max(10, base*season + 0.0004*spend + 0.12*(visits/10) - 40*competitor + noise)
        records.append({
            "date": d.date(),
            "region_id": rid,
            "marketing_spend": round(spend, 2),
            "rep_visits": int(visits),
            "competitor_share": round(competitor, 3),
            "sales": round(sales, 2)
        })

sales = pd.DataFrame(records)
sales.to_csv(RAW / "sales.csv", index=False)

marketing = sales[["date","region_id","marketing_spend"]].copy()
marketing.to_csv(RAW / "marketing_spend.csv", index=False)

print("✅ Synthetic data written to data/raw/")
