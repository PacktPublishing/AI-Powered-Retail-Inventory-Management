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
print("\nPOS rows:", len(pos))
print("PO lines rows:", len(po_lines))

naive_join = pos.merge(po_lines, on="sku_id")
print("Naive join rows:", len(naive_join))

# The fix: attach store_id to PO lines FIRST, by joining through the PO header
po_lines_with_store = po_lines.merge(po_header[["po_id", "store_id", "order_date", "status"]], on="po_id")
joined = pos.merge(item_master, on="sku_id").merge(po_lines_with_store, on=["store_id", "sku_id"], how="left")
print("\nJoined shape:", joined.shape)