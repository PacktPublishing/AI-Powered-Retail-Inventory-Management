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

# Which subcategories actually drove the lift, versus just riding along
skus_cat = item[item["category"] == cat]
s2 = sales[sales["sku_id"].isin(skus_cat["sku_id"])].merge(
    skus_cat[["sku_id", "subcategory"]], on="sku_id")

promo_mask2 = (s2["date"] >= p["start_date"]) & (s2["date"] <= p["end_date"])
base_mask2 = (s2["date"] >= baseline_start) & (s2["date"] < p["start_date"])
promo_days_n = (p["end_date"] - p["start_date"]).days

by_subcat_promo = s2[promo_mask2].groupby("subcategory")["units_sold"].sum()
by_subcat_base = s2[base_mask2].groupby("subcategory")["units_sold"].sum() / 21 * promo_days_n
share_shift = (by_subcat_promo / by_subcat_promo.sum()) - (by_subcat_base / by_subcat_base.sum())
print(share_shift.sort_values())