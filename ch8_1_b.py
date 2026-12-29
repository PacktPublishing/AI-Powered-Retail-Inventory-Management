import pandas as pd

item = pd.read_csv("data/dim_item.csv", parse_dates=["launch_date"])
sales = pd.read_csv("data/fact_sales_sku_company_daily.csv", parse_dates=["date"])
bridge = pd.read_csv("data/bridge_store_assortment.csv")

new_sku = "SKU001250"    # Apparel-Women, launched 2025-10-01
candidate = item[item["sku_id"] == new_sku].iloc[0]

same_subcat_matched = item[(item["subcategory"] == candidate["subcategory"]) & (item["sku_id"] != new_sku)
                            & (item["launch_date"] < "2024-06-01") & (item["abc_class"] == candidate["abc_class"])].copy()
same_subcat_matched["price_diff"] = (same_subcat_matched["unit_retail_price"] - candidate["unit_retail_price"]).abs()
proxy_better = same_subcat_matched.sort_values("price_diff").iloc[0]

proxy_better_hist = sales[sales["sku_id"] == proxy_better["sku_id"]].sort_values("date")
proxy_better_first30 = proxy_better_hist[proxy_better_hist["date"] >= proxy_better["launch_date"]].head(30)
print("Better-matched proxy (same ABC class) first 30 days:", proxy_better_first30["units_sold"].sum(), "units")