import pandas as pd
daily = pd.read_csv("data/fact_disruption_scenario_daily_impact.csv", parse_dates=["date"])
summary = pd.read_csv("data/fact_disruption_scenario_impact_summary.csv")

summary2 = summary.merge(pd.read_csv("data/dim_item.csv")[["sku_id", "unit_cost", "unit_retail_price"]], on="sku_id")
summary2["margin_at_risk"] = summary2["total_lost_sales_units"] * (summary2["unit_retail_price"] - summary2["unit_cost"])
print(f"Total revenue at risk: $ {summary2['total_revenue_at_risk'].sum():,.0f}")
print(f"Total MARGIN at risk (the real P&L hit): $ {summary2['margin_at_risk'].sum():,.0f}")
print(f"Stores affected: {summary2['store_id'].nunique()}")
print(f"Total stockout store-days: {summary2['stockout_days'].sum():,}")
