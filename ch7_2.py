import pandas as pd

sales = pd.read_csv("data/fact_sales_sku_company_daily.csv", parse_dates=["date"])
item = pd.read_csv("data/dim_item.csv")
dd = pd.read_csv("data/dim_date.csv", parse_dates=["date"])

s = sales.merge(item[["sku_id", "category"]], on="sku_id").merge(dd[["date", "is_festival_window"]], on="date")
uplift = s.groupby(["category", "is_festival_window"])["units_sold"].mean().unstack()
uplift["lift"] = uplift[True] / uplift[False]
print(uplift.sort_values("lift", ascending=False)["lift"])
