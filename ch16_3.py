import pandas as pd, numpy as np

bridge = pd.read_csv("data/bridge_store_assortment.csv")
item = pd.read_csv("data/dim_item.csv")
bridge_sup = pd.read_csv("data/bridge_item_supplier.csv")

sku_id, store_id = "SKU000030", "ST0018"    # our running example, currently out of stock
row = bridge[(bridge["sku_id"] == sku_id) & (bridge["store_id"] == store_id)].iloc[0]
sup_id = bridge_sup[(bridge_sup["sku_id"] == sku_id) & (bridge_sup["is_primary"])]["supplier_id"].iloc[0]
unit_cost = item[item["sku_id"] == sku_id]["unit_cost"].iloc[0]

on_hand = 17
order_qty = int(np.ceil((row["max_stock_units"] - on_hand) / row["case_pack"])) * row["case_pack"]
draft_po = {
    "sku_id": sku_id, "store_id": store_id, "supplier_id": sup_id,
    "order_qty": order_qty, "unit_cost": unit_cost,
    "line_total": round(order_qty * unit_cost, 2),
    "status": "DRAFT - awaiting approval",
}
print(draft_po)
