import pandas as pd, numpy as np

sales = pd.read_csv("data/fact_sales_sku_company_daily.csv", parse_dates=["date"])

# ABC: cumulative revenue contribution
annual_value = sales.groupby("sku_id")["revenue"].sum().sort_values(ascending=False)
cum_pct = annual_value.cumsum() / annual_value.sum()
abc = pd.cut(cum_pct, bins=[0, 0.7, 0.9, 1.0], labels=["A", "B", "C"])

# XYZ: coefficient of variation on WEEKLY totals (daily-grain CoV is misleadingly high for
# almost every SKU because of ordinary weekday/weekend variation)
sales["week"] = sales["date"].dt.to_period("W")
weekly = sales.groupby(["sku_id", "week"])["units_sold"].sum().reset_index()
cov = weekly.groupby("sku_id")["units_sold"].agg(["mean", "std"])
cov["cov"] = cov["std"] / cov["mean"].replace(0, np.nan)
xyz = pd.cut(cov["cov"], bins=[0, 0.5, 1.0, np.inf], labels=["X", "Y", "Z"])

segments = pd.DataFrame({"abc": abc, "xyz": xyz}).dropna()
print(segments.value_counts().unstack(fill_value=0))
