import pandas as pd

po_h = pd.read_csv("data/fact_purchase_orders_network_header.csv")
po_l = pd.read_csv("data/fact_purchase_orders_network_lines.csv")
supplier = pd.read_csv("data/dim_supplier.csv")

po_totals = po_l.groupby("po_id")["order_qty"].sum().reset_index()
merged = po_totals.merge(po_h[["po_id", "supplier_id"]], on="po_id").merge(
    supplier[["supplier_id", "moq_units"]], on="supplier_id")
below_moq = merged[merged["order_qty"] < merged["moq_units"]]
print(f"Whole POs below their supplier's MOQ: {len(below_moq)} of {len(merged)} ({len(below_moq)/len(merged):.0%})")
