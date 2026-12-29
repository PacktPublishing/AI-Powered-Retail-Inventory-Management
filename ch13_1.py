import pandas as pd

inv = pd.read_csv("data/fact_inventory_snapshot_monthly_network.csv")
phantom = inv[inv["is_phantom_or_negative"]]

print(f"Phantom/negative rows network-wide (all 36 months): {len(phantom)} of {len(inv)}")
print(phantom.groupby("store_id").size().sort_values(ascending=False).head(5))
print(phantom.groupby("month").size().tail(6))
