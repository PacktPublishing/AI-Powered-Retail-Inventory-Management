import pandas as pd

item = pd.read_csv("data/dim_item.csv")
sales = pd.read_csv("data/fact_sales_sku_company_daily.csv", parse_dates=["date"])

z_class = item[item["xyz_class"] == "Z"]
print(f"{len(z_class)} Z-class (intermittent) SKUs out of {len(item)} total")

sku_id = z_class["sku_id"].iloc[0]
s = sales[sales["sku_id"] == sku_id].sort_values("date").set_index("date")["units_sold"]
zero_day_pct = (s == 0).mean()
print(f"SKU {sku_id}: {zero_day_pct:.1%} of days have zero sales, mean when nonzero: {s[s>0].mean():.1f}")
