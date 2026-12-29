import pandas as pd, numpy as np

bridge = pd.read_csv("data/bridge_store_assortment.csv")
supplier = pd.read_csv("data/dim_supplier.csv")
bridge_sup = pd.read_csv("data/bridge_item_supplier.csv")

sku_id, store_id = "SKU000030", "ST0018"
row = bridge[(bridge["sku_id"] == sku_id) & (bridge["store_id"] == store_id)].iloc[0]
sup_id = bridge_sup[(bridge_sup["sku_id"] == sku_id) & (bridge_sup["is_primary"])]["supplier_id"].iloc[0]
sup = supplier[supplier["supplier_id"] == sup_id].iloc[0]

on_hand = 17    # on-hand at the latest snapshot, from Chapter 4
raw_order_qty = row["max_stock_units"] - on_hand
case_pack_qty = int(np.ceil(raw_order_qty / row["case_pack"])) * row["case_pack"]
final_qty = max(case_pack_qty, sup["moq_units"])

print(f"Raw need: {raw_order_qty:.0f} | After case-pack rounding: {case_pack_qty} | "
      f"Supplier MOQ: {sup['moq_units']} | Final order qty: {final_qty}")
