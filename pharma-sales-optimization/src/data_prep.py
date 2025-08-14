import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
PROC.mkdir(parents=True, exist_ok=True)

def load_data():
    sales = pd.read_csv(RAW / "sales.csv", parse_dates=["date"])
    regions = pd.read_csv(RAW / "regions.csv")
    return sales, regions

def feature_engineer(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["month"] = df["date"].dt.month
    df["quarter"] = df["date"].dt.quarter
    df["year"] = df["date"].dt.year
    # simple lag by region
    df = df.sort_values(["region_id","date"])
    df["sales_lag1"] = df.groupby("region_id")["sales"].shift(1)
    df["visits_lag1"] = df.groupby("region_id")["rep_visits"].shift(1)
    df["spend_lag1"] = df.groupby("region_id")["marketing_spend"].shift(1)
    df = df.dropna()
    return df

def build_dataset():
    sales, regions = load_data()
    df = sales.merge(regions, on="region_id", how="left")
    df = feature_engineer(df)
    df.to_csv(PROC / "model_data.csv", index=False)
    return df

if __name__ == "__main__":
    df = build_dataset()
    print("✅ Wrote data/processed/model_data.csv with", len(df), "rows")
