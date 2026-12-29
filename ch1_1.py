import pandas as pd

item = pd.read_csv("data/dim_item.csv")
inv = pd.read_csv("data/fact_inventory_snapshot_monthly_network.csv")
inv = inv.merge(item[["sku_id", "unit_cost"]], on="sku_id")

latest = inv[inv["month"] == inv["month"].max()].copy()
latest["inventory_value"] = latest["on_hand_physical"] * latest["unit_cost"]

stockout_rate = (latest["on_hand_physical"] <= 0).mean()
overstock_rate = (latest["on_hand_physical"] > latest.groupby("sku_id")["on_hand_physical"]
                   .transform("mean") * 1.8).mean()
total_working_capital = latest["inventory_value"].sum()

print(f"Store-SKU combos out of stock: {stockout_rate:.1%}")
print(f"Store-SKU combos meaningfully overstocked: {overstock_rate:.1%}")
print(f"Working capital tied up in stock (latest month): $ {total_working_capital:,.0f}")
