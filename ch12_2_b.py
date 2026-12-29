import pandas as pd

po_l2 = pd.read_csv("data/fact_purchase_orders_network_lines.csv")
bridge_sup = pd.read_csv("data/bridge_item_supplier.csv")

merged2 = po_l2.merge(bridge_sup[["sku_id", "price_break_qty_1", "price_break_qty_2"]], on="sku_id", how="left")
print("PO lines clearing the first price break (500 units):", (merged2["order_qty"] >= merged2["price_break_qty_1"]).mean())
print(merged2["order_qty"].describe()[["mean", "50%", "max"]])
