import pandas as pd

bridge = pd.read_csv("data/bridge_store_assortment.csv")
item = pd.read_csv("data/dim_item.csv")
sales = pd.read_csv("data/fact_sales_inventory_detail_daily.csv")
detail_items = pd.read_csv("data/detail_subset_items.csv")["sku_id"]

store_id = "ST0018"
store_assort = bridge[(bridge["store_id"] == store_id) & (bridge["sku_id"].isin(detail_items))].merge(
    item[["sku_id", "abc_class", "unit_retail_price"]], on="sku_id")
store_sales = sales[sales["store_id"] == store_id].groupby("sku_id")["revenue"].sum()
store_assort["total_revenue"] = store_assort["sku_id"].map(store_sales).fillna(0)
store_assort["revenue_share"] = store_assort["total_revenue"] / store_assort["total_revenue"].sum()

long_tail = store_assort[(store_assort["abc_class"] == "C") & (store_assort["revenue_share"] < 0.0005)]
print(f"Total SKUs at {store_id} with real revenue history: {len(store_assort)}")
print(f"Long-tail rationalization candidates: {len(long_tail)}")
print(f"Combined revenue share of these candidates: {long_tail['revenue_share'].sum():.2%}")
print(f"Planogram facings tied up: {long_tail['planogram_facings'].sum()} of {store_assort['planogram_facings'].sum()} total")
