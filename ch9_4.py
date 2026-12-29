import pandas as pd
import pulp

item = pd.read_csv("data/dim_item.csv")
bridge = pd.read_csv("data/bridge_store_assortment.csv")
store_id = "ST0018"
detail_items = pd.read_csv("data/detail_subset_items.csv")["sku_id"]

skus = bridge[(bridge["store_id"] == store_id) & (bridge["sku_id"].isin(detail_items))].merge(
    item[["sku_id", "abc_class", "unit_cost", "unit_retail_price"]], on="sku_id")
skus = skus[skus["abc_class"] == "A"].head(8).reset_index(drop=True)
skus["margin_per_unit"] = skus["unit_retail_price"] - skus["unit_cost"]

TRUCK_CAPACITY_UNITS = 2000

prob = pulp.LpProblem("order_allocation", pulp.LpMaximize)
order_vars = {i: pulp.LpVariable(f"order_{row.sku_id}", lowBound=0, cat="Integer")
              for i, row in skus.iterrows()}

prob += pulp.lpSum(order_vars[i] * skus.loc[i, "margin_per_unit"] for i in skus.index)
prob += pulp.lpSum(order_vars[i] for i in skus.index) <= TRUCK_CAPACITY_UNITS
for i in skus.index:
    prob += order_vars[i] <= skus.loc[i, "max_stock_units"]

prob.solve(pulp.PULP_CBC_CMD(msg=0))
skus["optimal_order_qty"] = [order_vars[i].value() for i in skus.index]
print(skus[["sku_id", "margin_per_unit", "max_stock_units", "optimal_order_qty"]].to_string(index=False))
print("Total units ordered:", skus["optimal_order_qty"].sum(), "/ capacity", TRUCK_CAPACITY_UNITS)
print("Total expected margin: $", (skus["optimal_order_qty"] * skus["margin_per_unit"]).sum().round(2))
