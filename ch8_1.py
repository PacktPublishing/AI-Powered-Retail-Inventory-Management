import pandas as pd

item = pd.read_csv("data/dim_item.csv", parse_dates=["launch_date"])
sales = pd.read_csv("data/fact_sales_sku_company_daily.csv", parse_dates=["date"])
bridge = pd.read_csv("data/bridge_store_assortment.csv")

new_sku = "SKU001250"    # Apparel-Women, launched 2025-10-01
candidate = item[item["sku_id"] == new_sku].iloc[0]

same_subcat = item[(item["subcategory"] == candidate["subcategory"]) & (item["sku_id"] != new_sku)
                    & (item["launch_date"] < "2024-06-01")].copy()
same_subcat["price_diff"] = (same_subcat["unit_retail_price"] - candidate["unit_retail_price"]).abs()
proxy_naive = same_subcat.sort_values("price_diff").iloc[0]

new_hist = sales[sales["sku_id"] == new_sku].sort_values("date")
new_first30 = new_hist[new_hist["date"] >= candidate["launch_date"]].head(30)
proxy_hist = sales[sales["sku_id"] == proxy_naive["sku_id"]].sort_values("date")
proxy_first30 = proxy_hist[proxy_hist["date"] >= proxy_naive["launch_date"]].head(30)

print("New item first 30 days:", new_first30["units_sold"].sum(), "units")
print("Naive proxy (price-matched only) first 30 days:", proxy_first30["units_sold"].sum(), "units")


print(item[item["sku_id"] == new_sku][["abc_class", "xyz_class"]])
print(item[item["sku_id"] == proxy_naive["sku_id"]][["abc_class", "xyz_class"]])
print("New item carried by", (bridge["sku_id"] == new_sku).sum(), "stores")
print("Naive proxy carried by", (bridge["sku_id"] == proxy_naive["sku_id"]).sum(), "stores")
