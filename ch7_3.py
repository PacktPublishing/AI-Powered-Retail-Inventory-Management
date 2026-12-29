import pandas as pd

sales = pd.read_csv("data/fact_sales_store_category_daily.csv", parse_dates=["date"])
store = pd.read_csv("data/dim_store.csv")
weather = pd.read_csv("data/fact_weather_daily.csv", parse_dates=["date"])
promo = pd.read_csv("data/dim_promotions_calendar.csv", parse_dates=["start_date", "end_date"])

store_region = store.set_index("store_id")["region"]
sales["region"] = sales["store_id"].map(store_region)
sales = sales[sales["region"] != "National"]

merged = sales.merge(weather, on=["region", "date"], how="left")

for cat in sorted(merged["category"].unique()):
    sub = merged[merged["category"] == cat]
    corr_temp = sub["units_sold"].corr(sub["temp_max_c"])
    corr_rain = sub["units_sold"].corr(sub["rainfall_mm"])
    print(f"{cat:25s} corr with temp: {corr_temp:+.3f}  corr with rainfall: {corr_rain:+.3f}")

# Confirm the suspected confound: does festival timing cluster in cooler months?
print("\nAvg temp by month:")
print(weather.assign(month=weather["date"].dt.month).groupby("month")["temp_max_c"].mean().round(1))

fest = promo[promo["festival"].notna()]
print("\nFestival promos by month:")
print(fest["start_date"].dt.month.value_counts().sort_index())