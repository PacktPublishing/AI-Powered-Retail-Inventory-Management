import pandas as pd

inv = pd.read_csv("data/fact_inventory_snapshot_monthly_network.csv")
bridge = pd.read_csv("data/bridge_store_assortment.csv")
item = pd.read_csv("data/dim_item.csv")
supplier = pd.read_csv("data/dim_supplier.csv")
sc = pd.read_csv("data/fact_supplier_scorecard_monthly.csv", parse_dates=["month"])

latest_month = inv["month"].max()
latest = inv[inv["month"] == latest_month].merge(
    bridge[["store_id", "sku_id", "min_stock_units"]], on=["store_id", "sku_id"]).merge(
    item[["sku_id", "abc_class", "unit_cost"]], on="sku_id")

# 1. Urgent reorders: A-class below reorder point (Chapters 3, 16)
urgent_reorders = latest[(latest["abc_class"] == "A") & (latest["on_hand_system"] < latest["min_stock_units"])]

# 2. Phantom/negative inventory needing correction (Chapter 5)
phantom = inv[(inv["is_phantom_or_negative"]) & (inv["month"] == latest_month)]

# 3. Aged/overstock candidates (Chapter 11)
avg_by_sku = latest.groupby("sku_id")["on_hand_physical"].transform("mean")
aged = latest[latest["on_hand_physical"] > avg_by_sku * 2.5]

# 4. Supplier delay escalations (Chapter 16)
sc_m = sc.merge(supplier[["supplier_id", "lead_time_days"]], on="supplier_id")
sc_latest = sc_m[sc_m["month"] == sc_m["month"].max()].copy()
sc_latest["delay_days"] = sc_latest["avg_lead_time_actual_days"] - sc_latest["lead_time_days"]
delayed_suppliers = sc_latest[sc_latest["delay_days"] > sc_latest["lead_time_days"] * 0.2]

print("MORNING EXCEPTION REPORT")
print("========================")
print(f"1. Urgent reorders (A-class below reorder point): {len(urgent_reorders):,}")
print(f"2. Phantom/negative inventory flags: {len(phantom):,}")
print(f"3. Aged/overstock candidates: {len(aged):,}")
print(f"4. Suppliers running >20% over stated lead time: {len(delayed_suppliers)}")
