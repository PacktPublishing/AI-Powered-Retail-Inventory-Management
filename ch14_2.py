import pandas as pd

daily = pd.read_csv("data/fact_disruption_scenario_daily_impact.csv", parse_dates=["date"])
summary = pd.read_csv("data/fact_disruption_scenario_impact_summary.csv")

worst = summary.sort_values("total_revenue_at_risk", ascending=False).iloc[0]
print(worst)

trace = daily[(daily["store_id"] == worst["store_id"]) & (daily["sku_id"] == worst["sku_id"])].sort_values("date")
print(f"First actual stockout date: {trace[trace['is_stockout']]['date'].min().date()}")
