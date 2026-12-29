import pandas as pd

sc = pd.read_csv("data/fact_supplier_scorecard_monthly.csv", parse_dates=["month"])
supplier = pd.read_csv("data/dim_supplier.csv")
sc = sc.merge(supplier[["supplier_id", "lead_time_days"]], on="supplier_id")

latest = sc[sc["month"] == sc["month"].max()].copy()
latest["delay_days"] = latest["avg_lead_time_actual_days"] - latest["lead_time_days"]
flagged = latest[latest["delay_days"] > latest["lead_time_days"] * 0.2]

print(f"Suppliers running >20% over stated lead time this month: {len(flagged)} of {len(latest)}")
print(flagged.sort_values("delay_days", ascending=False)[["supplier_id", "lead_time_days", "avg_lead_time_actual_days", "delay_days"]].head(5).to_string(index=False))
