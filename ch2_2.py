import pandas as pd, numpy as np
from scipy.stats import norm

item = pd.read_csv("data/dim_item.csv")
supplier = pd.read_csv("data/dim_supplier.csv")
bridge_sup = pd.read_csv("data/bridge_item_supplier.csv")
assort = pd.read_csv("data/bridge_store_assortment.csv")
detail = pd.read_csv("data/fact_sales_inventory_detail_daily.csv")

# pick an A-class SKU that has real store-level daily history in the detail subset
detail_skus = set(detail["sku_id"].unique())
sku_id = [s for s in item[item["abc_class"] == "A"]["sku_id"] if s in detail_skus][0]
store_id = detail[detail["sku_id"] == sku_id]["store_id"].iloc[0]

sup_id = bridge_sup[(bridge_sup["sku_id"] == sku_id) & (bridge_sup["is_primary"])]["supplier_id"].iloc[0]
sup = supplier[supplier["supplier_id"] == sup_id].iloc[0]
store_row = assort[(assort["sku_id"] == sku_id) & (assort["store_id"] == store_id)].iloc[0]

# REAL mean and std of daily demand, computed from 3 years of this store-SKU's actual sales —
# not an assumed "demand is X% of the mean" multiplier
hist = detail[(detail["sku_id"] == sku_id) & (detail["store_id"] == store_id)]["units_sold"]
daily_demand, demand_std = hist.mean(), hist.std()

lead_time, lead_time_std = sup["lead_time_days"], sup["lead_time_std_days"]
holding_cost_pct = 0.20                    # annual holding cost as % of unit cost — a real
                                            # policy input you'd get from Finance, not the data
order_cost = 500                           # $ per order — likewise a real cost-to-serve input

annual_demand = daily_demand * 365
unit_cost = item[item["sku_id"] == sku_id]["unit_cost"].iloc[0]
eoq = np.sqrt((2 * annual_demand * order_cost) / (holding_cost_pct * unit_cost))

z = norm.ppf(0.98)  # 98% service level, A-class per Safety_Stock_Service_Level_Policy.md
safety_stock = z * np.sqrt(lead_time * demand_std**2 + (daily_demand**2) * lead_time_std**2)
reorder_point = daily_demand * lead_time + safety_stock

print(f"SKU {sku_id} at Store {store_id} | daily demand {daily_demand:.2f} (std {demand_std:.2f}, "
      f"from actual 3-year history) | lead time {lead_time}d")
print(f"EOQ: {eoq:.0f} units | Safety stock: {safety_stock:.1f} | Reorder point: {reorder_point:.1f}")
print(f"Reference: this combo's reorder point in the assortment file is {store_row['min_stock_units']}")
