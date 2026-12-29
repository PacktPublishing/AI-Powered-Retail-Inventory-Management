import pandas as pd, numpy as np

sales = pd.read_csv("data/fact_sales_sku_company_daily.csv", parse_dates=["date"])
item = pd.read_csv("data/dim_item.csv")
dd = pd.read_csv("data/dim_date.csv", parse_dates=["date"])

cat = "Seasonal-Festive"
skus = item[item["category"] == cat]["sku_id"]
s = sales[sales["sku_id"].isin(skus)].groupby("date")["units_sold"].sum().reset_index()
s = s.merge(dd[["date", "is_festival_window", "day_of_week", "festival", "year"]], on="date")

train = s[s["date"] < "2025-10-01"]
test = s[(s["date"] >= "2025-10-16") & (s["date"] <= "2025-10-24")].reset_index(drop=True)

dow_avg = train[~train["is_festival_window"]].groupby("day_of_week")["units_sold"].mean()
baseline_pred = test["day_of_week"].map(dow_avg).values

festival_lift = 7.528365
signal_pred = np.where(test["is_festival_window"], baseline_pred * festival_lift, baseline_pred)

def wape(a, p): return np.abs(a - p).sum() / np.abs(a).sum()
actual = test["units_sold"].values
print(f"Baseline (day-of-week only) WAPE: {wape(actual, baseline_pred):.1%}")
print(f"With festival signal added WAPE:  {wape(actual, signal_pred):.1%}")

# Is the festival-lift multiplier itself stable, or trending?
dow_avg_all = s[(s["date"] < "2025-10-01") & (~s["is_festival_window"])].groupby("day_of_week")["units_sold"].mean()
halloween = s[s["festival"] == "Halloween"].copy()
halloween["dow_baseline"] = halloween["day_of_week"].map(dow_avg_all)
lift_by_year = halloween.groupby("year").apply(lambda g: g["units_sold"].sum() / g["dow_baseline"].sum())
print("\nHalloween lift by year:")
print(lift_by_year.round(2))