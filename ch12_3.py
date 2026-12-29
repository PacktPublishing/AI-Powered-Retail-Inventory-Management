import pandas as pd

sc = pd.read_csv("data/fact_supplier_scorecard_monthly.csv", parse_dates=["month"])
recent = sc[sc["month"] >= "2025-07-01"]
worst = recent.groupby("supplier_id")["otif_pct"].mean().sort_values().index[0]
print(f"Worst-performing supplier by recent OTIF: {worst}")
print(sc[sc["supplier_id"] == worst][["month", "otif_pct", "defect_rate_pct", "fill_rate_pct"]].tail(12).to_string(index=False))
