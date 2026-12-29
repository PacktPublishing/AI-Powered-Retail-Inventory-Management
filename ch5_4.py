import pandas as pd

detail = pd.read_csv("data/fact_sales_inventory_detail_daily.csv")
monthly = pd.read_csv("data/fact_inventory_snapshot_monthly_network.csv")

detail["mismatch"] = (detail["on_hand_system"] - detail["on_hand_physical"]).abs()
glitches = detail[detail["mismatch"] > 0]
print(f"Store-SKU-days with a system/physical mismatch: {len(glitches)} ({len(glitches)/len(detail):.2%})")

phantom_network = monthly[monthly["is_phantom_or_negative"]]
print(f"Network-wide phantom/negative inventory rows: {len(phantom_network)}")
print(phantom_network.groupby("store_id").size().sort_values(ascending=False).head(10))
