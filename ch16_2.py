import pandas as pd

inv = pd.read_csv("data/fact_inventory_snapshot_monthly_network.csv")
bridge = pd.read_csv("data/bridge_store_assortment.csv")
item = pd.read_csv("data/dim_item.csv")

latest = inv[inv["month"] == inv["month"].max()].merge(
    bridge[["store_id", "sku_id", "min_stock_units"]], on=["store_id", "sku_id"])
low_stock = latest[latest["on_hand_system"] < latest["min_stock_units"]].merge(
    item[["sku_id", "abc_class"]], on="sku_id")

print(f"Low-stock alerts this snapshot: {len(low_stock)}")
print(low_stock["abc_class"].value_counts())

a_class_digest = low_stock[low_stock["abc_class"] == "A"].groupby("store_id").size().sort_values(ascending=False).head(5)
print(a_class_digest)
