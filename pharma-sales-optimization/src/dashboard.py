import streamlit as st
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
RAW = ROOT / "data" / "raw"

st.set_page_config(page_title="Pharma Sales Optimization", layout="wide")

st.title("📊 Pharma Sales Optimization Dashboard")

with st.sidebar:
    st.markdown("### Files")
    st.write("**outputs/** contains forecast and optimized allocation.")
    st.write("**data/raw/** contains synthetic inputs.")

# Load data
regions = pd.read_csv(RAW / "regions.csv")
sales = pd.read_csv(RAW / "sales.csv", parse_dates=["date"])
forecast_path = OUT / "forecast.csv"
alloc_path = OUT / "allocation.csv"

tab1, tab2, tab3 = st.tabs(["EDA", "Forecast", "Optimization"])

with tab1:
    st.subheader("Exploratory view")
    st.write("Sales by region (last 6 months)")
    recent = sales[sales["date"] >= sales["date"].max() - pd.offsets.MonthBegin(6)]
    st.dataframe(recent.groupby("region_id")["sales"].sum().reset_index().sort_values("sales", ascending=False))

with tab2:
    if forecast_path.exists():
        st.subheader("Forecasts (test period)")
        fc = pd.read_csv(forecast_path, parse_dates=["date"])
        st.dataframe(fc.head(50))
    else:
        st.info("Run forecasting first (scripts/run_pipeline.py).")

with tab3:
    if alloc_path.exists():
        st.subheader("Recommended Allocation")
        alloc = pd.read_csv(alloc_path)
        st.dataframe(alloc)
    else:
        st.info("Run optimization first (scripts/run_pipeline.py).")
