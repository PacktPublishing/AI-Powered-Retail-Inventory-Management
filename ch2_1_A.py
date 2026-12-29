import pandas as pd, numpy as np

sales = pd.read_csv("data/fact_sales_sku_company_daily.csv", parse_dates=["date"])

# WRONG: coefficient of variation on raw daily data
daily_cov = sales.groupby("sku_id")["units_sold"].agg(["mean", "std"])
daily_cov["cov"] = daily_cov["std"] / daily_cov["mean"]
print("Daily CoV: % of SKUs landing Z (erratic, CoV > 1.0)")
print(f"{(daily_cov['cov'] > 1.0).mean():.1%}")

# RIGHT: coefficient of variation on weekly totals
sales["week"] = sales["date"].dt.to_period("W")
weekly = sales.groupby(["sku_id", "week"])["units_sold"].sum().reset_index()
weekly_cov = weekly.groupby("sku_id")["units_sold"].agg(["mean", "std"])
weekly_cov["cov"] = weekly_cov["std"] / weekly_cov["mean"]
print("Weekly CoV: % of SKUs landing Z (erratic, CoV > 1.0)")
print(f"{(weekly_cov['cov'] > 1.0).mean():.1%}")