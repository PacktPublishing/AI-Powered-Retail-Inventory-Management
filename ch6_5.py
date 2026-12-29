import pandas as pd

dd = pd.read_csv("data/dim_date.csv", parse_dates=["date"])
promo = pd.read_csv("data/dim_promotions_calendar.csv", parse_dates=["start_date", "end_date"])
item = pd.read_csv("data/dim_item.csv")

cat = item[item["sku_id"] == "SKU000044"]["category"].iloc[0]
print(dd[dd["date"] == "2025-12-27"][["date", "is_festival_window", "festival", "day_of_week"]])
print(promo[(promo["category"] == cat) & (promo["start_date"] <= "2025-12-27") & (promo["end_date"] >= "2025-12-27")])
