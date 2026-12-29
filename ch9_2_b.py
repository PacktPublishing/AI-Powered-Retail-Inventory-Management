import pandas as pd, numpy as np
from scipy.stats import norm

detail = pd.read_csv("data/fact_sales_inventory_detail_daily.csv")
bridge = pd.read_csv("data/bridge_store_assortment.csv")
item = pd.read_csv("data/dim_item.csv")
bridge_sup = pd.read_csv("data/bridge_item_supplier.csv")
supplier = pd.read_csv("data/dim_supplier.csv")

primary_sup = bridge_sup[bridge_sup["is_primary"]].drop_duplicates("sku_id").set_index("sku_id")
sup_lead = supplier.set_index("supplier_id")["lead_time_days"]
sup_lead_std = supplier.set_index("supplier_id")["lead_time_std_days"]
abc_map = item.set_index("sku_id")["abc_class"]
z_by_abc = {"A": norm.ppf(0.98), "B": norm.ppf(0.95), "C": norm.ppf(0.90)}

rows = []
for (sku, store), grp in detail.groupby(["sku_id", "store_id"]):
    d = grp["units_sold"]
    daily_mean, daily_std = d.mean(), d.std()
    if sku not in primary_sup.index:
        continue
    sup_id = primary_sup.loc[sku, "supplier_id"]
    lt, lt_std = sup_lead.get(sup_id, 14), sup_lead_std.get(sup_id, 3)
    abc, z = abc_map.get(sku, "C"), z_by_abc[abc_map.get(sku, "C")]
    safety = z * np.sqrt(lt * daily_std**2 + (daily_mean**2) * (lt_std**2))
    rows.append({"sku_id": sku, "store_id": store, "abc_class": abc,
                 "rop_recalculated": daily_mean * lt + safety})

recalc = pd.DataFrame(rows)
compare = recalc.merge(bridge[["sku_id", "store_id", "min_stock_units"]], on=["sku_id", "store_id"])
compare["pct_diff"] = (compare["rop_recalculated"] - compare["min_stock_units"]) / compare["min_stock_units"]
print("n combos compared:", len(compare))
print(compare.groupby("abc_class")["pct_diff"].describe()[["mean", "std", "min", "max"]])

outliers = compare[compare["pct_diff"].abs() > 0.5]
print(len(outliers), "combos with >50% discrepancy")
print(outliers.sort_values("pct_diff", ascending=False).head(2)[["sku_id", "store_id", "abc_class", "rop_recalculated", "min_stock_units", "pct_diff"]])