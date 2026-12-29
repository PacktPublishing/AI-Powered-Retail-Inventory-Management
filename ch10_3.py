import pandas as pd

dc_inv = pd.read_csv("data/fact_dc_inventory_pipeline_weekly.csv")
store_dc = pd.read_csv("data/bridge_store_to_dc.csv")
detail = pd.read_csv("data/fact_sales_inventory_detail_daily.csv", parse_dates=["date"])

sku_id, store_id = "SKU000030", "ST0018"    # our running example since Chapter 4
serving_dc = store_dc[store_dc["store_id"] == store_id]["dc_id"].iloc[0]
print(f"{store_id} is served by {serving_dc}")

latest_week = dc_inv["week"].max()
dc_row = dc_inv[(dc_inv["sku_id"] == sku_id) & (dc_inv["week"] == latest_week) & (dc_inv["dc_id"] == serving_dc)]
print(dc_row.to_string(index=False))

store_row = detail[(detail["sku_id"] == sku_id) & (detail["store_id"] == store_id) & (detail["date"] == detail["date"].max())]
print(store_row[["date", "on_hand_physical"]].to_string(index=False))
