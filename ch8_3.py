import pandas as pd

curve = pd.read_csv("data/dim_item_size_curve.csv")
size_sales = pd.read_csv("data/fact_sales_sku_size_daily.csv")

sku_id = curve["sku_id"].iloc[0]
print("Planned size curve (historical_pct_of_sales):")
print(curve[curve["sku_id"] == sku_id][["size", "historical_pct_of_sales"]].to_string(index=False))

actual = size_sales[size_sales["sku_id"] == sku_id].groupby("size")["units_sold"].sum()
actual_share = (actual / actual.sum()).round(4)
print("\nActual realized size share (full 3-year history):")
print(actual_share)
