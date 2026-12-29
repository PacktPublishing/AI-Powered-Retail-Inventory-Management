import pandas as pd

detail = pd.read_csv("data/fact_sales_inventory_detail_daily.csv", parse_dates=["date"])
bridge = pd.read_csv("data/bridge_store_assortment.csv")

latest = detail[detail["date"] == detail["date"].max()].merge(
    bridge[["store_id", "sku_id", "min_stock_units", "max_stock_units"]], on=["store_id", "sku_id"])
latest["status"] = "ok"
latest.loc[latest["on_hand_physical"] < latest["min_stock_units"], "status"] = "understock"
latest.loc[latest["on_hand_physical"] > latest["max_stock_units"] * 0.9, "status"] = "overstock"

for sku, grp in latest.groupby("sku_id"):
    over, under = grp[grp["status"] == "overstock"], grp[grp["status"] == "understock"]
    if len(over) > 0 and len(under) > 0:
        print(sku)
        print(pd.concat([over, under])[["store_id", "on_hand_physical", "min_stock_units", "max_stock_units", "status"]].to_string(index=False))
        break

