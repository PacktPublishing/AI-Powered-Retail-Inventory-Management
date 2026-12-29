import pandas as pd

bridge = pd.read_csv("data/bridge_store_assortment.csv")     # policy: reorder point
inv = pd.read_csv("data/fact_inventory_snapshot_monthly_network.csv")  # actual on-hand

latest = inv[inv["month"] == inv["month"].max()]
df = latest.merge(bridge[["store_id", "sku_id", "min_stock_units"]], on=["store_id", "sku_id"])
df["needs_reorder"] = df["on_hand_system"] < df["min_stock_units"]
print(df["needs_reorder"].sum(), "combos flagged out of", len(df))
