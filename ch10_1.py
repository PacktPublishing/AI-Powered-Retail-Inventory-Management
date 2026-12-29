import pandas as pd

bridge = pd.read_csv("data/bridge_store_assortment.csv")
store = pd.read_csv("data/dim_store.csv")
item = pd.read_csv("data/dim_item.csv", parse_dates=["launch_date"])

sku_id = "SKU001713"    # Footwear, launched 2025-11-01
combos = bridge[bridge["sku_id"] == sku_id].merge(store[["store_id", "format", "cluster"]], on="store_id")

TOTAL_INITIAL_SHIPMENT = 1000
combos["allocation_weight"] = combos["store_avg_daily_units"] / combos["store_avg_daily_units"].sum()
combos["allocated_units"] = (combos["allocation_weight"] * TOTAL_INITIAL_SHIPMENT).round().astype(int)
combos["allocated_units_case_rounded"] = (combos["allocated_units"] / combos["case_pack"]).round() * combos["case_pack"]

print(combos.sort_values("store_avg_daily_units", ascending=False)
      [["store_id", "format", "cluster", "store_avg_daily_units", "allocated_units_case_rounded"]].head(8).to_string(index=False))
print("Total allocated:", combos["allocated_units_case_rounded"].sum(), "vs target", TOTAL_INITIAL_SHIPMENT)
