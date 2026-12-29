import pandas as pd

bridge = pd.read_csv("data/bridge_store_assortment.csv")
store = pd.read_csv("data/dim_store.csv")

ecom_skus = bridge[bridge["store_id"] == "ECOM01"]
avg_store_skus = bridge[bridge["store_id"] != "ECOM01"].groupby("store_id").size().mean()
print(f"ECOM01 carries {len(ecom_skus)} SKUs vs. the average physical store's {avg_store_skus:.0f}")

bopis_transfers = pd.read_csv("data/fact_store_transfers.csv")
bopis_only = bopis_transfers[bopis_transfers["reason"] == "BOPIS demand shift"]
print(f"{len(bopis_only)} historical transfers tagged as BOPIS-driven demand shifts")
print(bopis_only["qty_units"].describe()[["mean", "50%", "max"]])
