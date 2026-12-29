import pandas as pd

inv = pd.read_csv("data/fact_inventory_snapshot_monthly_network.csv")
item = pd.read_csv("data/dim_item.csv")

latest = inv[inv["month"] == inv["month"].max()].merge(item[["sku_id", "unit_cost", "category"]], on="sku_id")
latest["inventory_value"] = latest["on_hand_physical"] * latest["unit_cost"]

avg_by_sku = latest.groupby("sku_id")["on_hand_physical"].transform("mean")
aged = latest[latest["on_hand_physical"] > avg_by_sku * 2.5]

print(f"Aged/overstock candidates: {len(aged)} of {len(latest)} store-SKU combos")
print(f"Inventory value tied up: $ {aged['inventory_value'].sum():,.0f}")
print(aged.groupby("category")["inventory_value"].sum().sort_values(ascending=False).head(5))
