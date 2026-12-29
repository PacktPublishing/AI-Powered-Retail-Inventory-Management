import pandas as pd

bridge_sup = pd.read_csv("data/bridge_item_supplier.csv")
event = pd.read_csv("data/dim_disruption_scenario_event.csv")
affected = event["affected_sku_list"].iloc[0].split(",")

sourcing = bridge_sup[bridge_sup["sku_id"].isin(affected)].groupby("sku_id").size()
dual_sourced = (sourcing > 1).sum()
print(f"Affected SKUs with a secondary supplier already on file: {dual_sourced} of {len(affected)}")
print(f"Affected SKUs with NO backup supplier: {len(affected) - dual_sourced}")
