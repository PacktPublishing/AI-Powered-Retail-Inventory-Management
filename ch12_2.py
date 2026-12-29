import pandas as pd

po_h = pd.read_csv("data/fact_purchase_orders_network_header.csv", parse_dates=["order_date"])
po_l = pd.read_csv("data/fact_purchase_orders_network_lines.csv")
supplier = pd.read_csv("data/dim_supplier.csv")

merged = po_l.merge(po_h[["po_id", "supplier_id", "order_date"]], on="po_id")
merged["week"] = merged["order_date"].dt.to_period("W")
weekly_vol = merged.groupby(["supplier_id", "week"])["order_qty"].sum().reset_index().merge(
    supplier[["supplier_id", "weekly_capacity_units"]], on="supplier_id")
weekly_vol["pct_of_capacity"] = weekly_vol["order_qty"] / weekly_vol["weekly_capacity_units"]
print(weekly_vol["pct_of_capacity"].describe()[["mean", "50%", "max"]])
print("Weeks where ordered volume exceeded capacity:", (weekly_vol["pct_of_capacity"] > 1).sum())
