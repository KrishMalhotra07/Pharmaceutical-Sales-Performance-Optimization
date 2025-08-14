import pandas as pd
from pathlib import Path
import pulp

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
PROC = ROOT / "data" / "processed"
OUT.mkdir(parents=True, exist_ok=True)


def run_optimization(total_visits=1500, budget=800000):
    # Load latest region list and coefficients
    df = pd.read_csv(PROC / "model_data.csv", parse_dates=["date"])
    last = df.groupby("region_id").tail(1).copy()
    coefs = pd.read_csv(OUT / "model_coefficients.csv", header=None, names=["feat","coef"]).set_index("feat")["coef"]

    # Marginal effects from linear model
    alpha_visits = max(0.0, coefs.get("rep_visits", 0.05))   # fallback positive
    alpha_spend  = max(0.0, coefs.get("marketing_spend", 0.0001))

    # LP: maximize sum (a1*visits_r + a2*spend_r) subject to sum(visits)=total_visits, sum(spend)=budget
    problem = pulp.LpProblem("ZS_Allocation", pulp.LpMaximize)

    visits = {r: pulp.LpVariable(f"visits_{r}", lowBound=50, upBound=400, cat=pulp.LpInteger) for r in last["region_id"]}
    spend  = {r: pulp.LpVariable(f"spend_{r}", lowBound=20_000, upBound=150_000, cat=pulp.LpContinuous) for r in last["region_id"]}

    # Objective
    problem += pulp.lpSum([alpha_visits*visits[r] + alpha_spend*spend[r] for r in last["region_id"]])

    # Constraints
    problem += pulp.lpSum([visits[r] for r in last["region_id"]]) <= total_visits, "TotalVisitsCap"
    problem += pulp.lpSum([spend[r]  for r in last["region_id"]]) <= budget, "TotalBudgetCap"

    # Solve
    problem.solve(pulp.PULP_CBC_CMD(msg=False))

    rows = []
    for r in last["region_id"]:
        rows.append({
            "region_id": r,
            "recommended_visits": int(visits[r].value()),
            "recommended_spend": round(spend[r].value(), 2)
        })
    alloc = pd.DataFrame(rows)
    alloc.to_csv(OUT / "allocation.csv", index=False)
    print("✅ Optimization results written to outputs/allocation.csv")

if __name__ == "__main__":
    run_optimization()
