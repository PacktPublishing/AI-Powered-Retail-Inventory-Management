import pandas as pd, numpy as np

item = pd.read_csv("data/dim_item.csv")
detail = pd.read_csv("data/fact_sales_inventory_detail_daily.csv")

sku_id, store_id = "SKU000030", "ST0018"          # same combo used in Video 2.2
sku = item[item["sku_id"] == sku_id].iloc[0]
unit_cost, price = sku["unit_cost"], sku["unit_retail_price"]
margin = price - unit_cost
holding_cost_pct = 0.20
holding_cost = unit_cost * holding_cost_pct
print(f"Margin per unit: $ {margin:.2f} | Holding cost per unit: $ {holding_cost:.3f}")

hist = detail[(detail["sku_id"] == sku_id) & (detail["store_id"] == store_id)].sort_values("date")["units_sold"]
period_days = 14                                    # matches this SKU's supplier lead time
period_demand = hist.rolling(period_days).sum().dropna().values   # empirical distribution
print(f"Mean 14-day demand: {period_demand.mean():.1f}")

order_qty_range = np.arange(max(period_demand.mean() - 80, 0), period_demand.mean() + 80, 4)
results = []
for q in order_qty_range:
    overstock_units = np.maximum(q - period_demand, 0)     # evaluated against EVERY historical
    understock_units = np.maximum(period_demand - q, 0)    # 14-day demand realization, not just the mean
    expected_overstock_cost = overstock_units.mean() * unit_cost * holding_cost_pct
    expected_understock_cost = understock_units.mean() * margin
    results.append((q, expected_overstock_cost, expected_understock_cost,
                     expected_overstock_cost + expected_understock_cost))

df = pd.DataFrame(results, columns=["order_qty", "overstock_cost", "understock_cost", "total_cost"])
best = df.loc[df["total_cost"].idxmin()]
print(best)

# sanity check against the textbook newsvendor formula: the optimal quantity SHOULD sit at the
# critical-ratio percentile of the demand distribution, not at its mean
critical_ratio = margin / (margin + unit_cost * holding_cost_pct)
print("critical ratio:", critical_ratio,
      "| empirical percentile of best_q:", (period_demand <= best["order_qty"]).mean())