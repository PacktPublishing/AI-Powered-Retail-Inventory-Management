import pandas as pd

item_master = pd.read_csv("data/dim_item.csv")
pos = pd.read_csv("data/fact_sales_inventory_detail_daily.csv")
po_header = pd.read_csv("data/fact_purchase_orders_network_header.csv")
po_lines = pd.read_csv("data/fact_purchase_orders_network_lines.csv")

print("Item master columns:", list(item_master.columns))
print("POS/stock ledger columns:", list(pos.columns))
print("PO header columns:", list(po_header.columns))
print("PO lines columns:", list(po_lines.columns))

# The trap: joining POS straight to PO lines on sku_id alone
print("POS rows:", len(pos))
print("PO lines rows:", len(po_lines))

naive_join = pos.merge(po_lines, on="sku_id")
print("Naive join rows:", len(naive_join))