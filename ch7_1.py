import pandas as pd

sales = pd.read_csv("data/fact_sales_sku_company_daily.csv", parse_dates=["date"])
item = pd.read_csv("data/dim_item.csv")
promo = pd.read_csv("data/dim_promotions_calendar.csv", parse_dates=["start_date", "end_date"])

cat = "Apparel-Men"
p = promo[(promo["category"] == cat) & (promo["start_date"] >= "2025-06-01")].iloc[0]
skus = item[item["category"] == cat]["sku_id"]
s = sales[sales["sku_id"].isin(skus)]

promo_mask = (s["date"] >= p["start_date"]) & (s["date"] <= p["end_date"])
promo_days_avg = s[promo_mask].groupby("date")["units_sold"].sum().mean()

baseline_start = p["start_date"] - pd.Timedelta(days=21)
baseline_mask = (s["date"] >= baseline_start) & (s["date"] < p["start_date"])
baseline_avg = s[baseline_mask].groupby("date")["units_sold"].sum().mean()

actual_lift = promo_days_avg / baseline_avg
print(f"Baseline daily units (3wk pre-promo): {baseline_avg:.0f}")
print(f"Promo-window daily units: {promo_days_avg:.0f}")
print(f"Actual measured lift: {actual_lift:.2f}x (calendar's target lift: {p['expected_lift_factor']})")
