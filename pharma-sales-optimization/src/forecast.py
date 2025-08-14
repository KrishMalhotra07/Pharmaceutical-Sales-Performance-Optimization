import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from datetime import timedelta

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
OUT = ROOT / "outputs"
OUT.mkdir(parents=True, exist_ok=True)

FEATS = [
    "marketing_spend","rep_visits","competitor_share",
    "population_k","affluence_index",
    "month","quarter","sales_lag1","visits_lag1","spend_lag1"
]
TARGET = "sales"

def train_and_forecast(horizon_months=3):
    df = pd.read_csv(PROC / "model_data.csv", parse_dates=["date"])
    # time split
    cutoff = df["date"].max() - pd.offsets.MonthBegin(horizon_months)
    train = df[df["date"] <= cutoff]
    test = df[df["date"] > cutoff]

    Xtr, ytr = train[FEATS], train[TARGET]
    Xte, yte = test[FEATS], test[TARGET]

    model = LinearRegression()
    model.fit(Xtr, ytr)
    pred = model.predict(Xte)
    mae = mean_absolute_error(yte, pred)

    # Save test forecasts aggregated to region
    test_out = test[["date","region_id"]].copy()
    test_out["sales_actual"] = yte.values
    test_out["sales_pred"] = pred
    test_out.to_csv(OUT / "forecast.csv", index=False)

    # export coefficients for optimization heuristics
    coefs = pd.Series(model.coef_, index=FEATS)
    coefs.to_csv(OUT / "model_coefficients.csv")
    with open(OUT / "model_metrics.txt","w") as f:
        f.write(f"MAE: {mae:.3f}\n")
    print(f"✅ Forecasts written to outputs/forecast.csv (MAE={mae:.2f})")

if __name__ == "__main__":
    train_and_forecast()
