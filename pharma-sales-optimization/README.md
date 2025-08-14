# Pharmaceutical Sales Performance Optimization (ZS-style Project)

This repo simulates a ZS Associates Decision Analytics project for a pharma client:
- Clean and explore sales & marketing data
- Forecast next-quarter sales
- Optimize sales rep visits and marketing spend across regions
- Visualize insights (Streamlit dashboard)

## 🔧 Tech stack
- Python 3.9+
- pandas, numpy, scikit-learn
- pulp (linear optimization)
- plotly
- streamlit

## 📂 Project structure
```
zs-pharma-sales-optimization/
├─ data/
│  ├─ raw/                      # synthetic source data
│  └─ processed/                # model-ready data (generated)
├─ outputs/                     # forecasts and allocation results (generated)
├─ src/
│  ├─ generate_data.py          # make synthetic data
│  ├─ data_prep.py              # load/merge/feature engineering
│  ├─ forecast.py               # train model & forecast
│  ├─ optimize_allocation.py    # LP optimization for visits/spend allocation
│  └─ dashboard.py              # Streamlit dashboard
├─ scripts/
│  └─ run_pipeline.py           # end-to-end run script
├─ requirements.txt
└─ README.md
```

## 🚀 Quickstart

```bash
# 0) Create & activate venv (optional)
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 1) Install dependencies
pip install -r requirements.txt

# 2) Generate synthetic data
python src/generate_data.py

# 3) Run the end-to-end pipeline
python scripts/run_pipeline.py

# 4) Launch the dashboard
streamlit run src/dashboard.py
```

## 📈 What you'll get
- `outputs/forecast.csv`: region-level sales forecasts
- `outputs/allocation.csv`: optimized visits/spend allocation recommendations
- Streamlit dashboard to explore EDA, forecasts, and optimization results.

## 🧪 Notes
- Data are synthetic & anonymized.
- Models are simple and readable by design for demonstration.
- Extend with causal inference, hierarchical forecasting, or MIP for richer realism.

## 📜 License
MIT
