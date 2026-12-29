import pandas as pd

inv = pd.read_csv("data/fact_inventory_snapshot_monthly_network.csv")
item = pd.read_csv("data/dim_item.csv")
sales = pd.read_csv("data/fact_sales_store_category_daily.csv", parse_dates=["date"])

inv = inv.merge(item[["sku_id", "unit_cost"]], on="sku_id")

last3 = sorted(inv["month"].unique())[-3:]
latest_q = inv[inv["month"].isin(last3)]
avg_inventory_value = (latest_q["on_hand_physical"] * latest_q["unit_cost"]).groupby(latest_q["month"]).sum().mean()

qtr_periods = pd.PeriodIndex(last3, freq="M")
sales_period = sales[sales["date"].dt.to_period("M").isin(qtr_periods)]
sales_period = sales_period.merge(
    item.groupby("category")["unit_cost"].mean().rename("avg_unit_cost"), on="category")

cogs_qtr = (sales_period["units_sold"] * sales_period["avg_unit_cost"]).sum()
turns_qtr = cogs_qtr / avg_inventory_value
weeks_of_cover = 13 / turns_qtr

print(f"Avg inventory value (at cost): $ {avg_inventory_value:,.0f}")
print(f"Real COGS for the quarter: $ {cogs_qtr:,.0f}")
print(f"Inventory turns (annualized): {turns_qtr*4:.2f}")
print(f"Weeks of cover: {weeks_of_cover:.1f}")

sales_period_cat = sales_period.groupby("category").apply(
    lambda g: (g["units_sold"] * g["avg_unit_cost"]).sum())
print(sales_period_cat.sort_values(ascending=False))