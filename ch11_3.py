import pandas as pd

item = pd.read_csv("data/dim_item.csv")
md = pd.read_csv("data/fact_markdown_price_history.csv")
elasticity = md.groupby("markdown_pct")["estimated_sellthrough_lift"].mean()

sku = item[item["abc_class"] == "C"].iloc[0]
remaining_stock = 180
base_weekly_units = 8

results = []
for pct in [0, 10, 20, 30, 40]:
    new_price = sku["unit_retail_price"] * (1 - pct / 100)
    lift = elasticity.loc[pct]
    projected_weekly_units = base_weekly_units * (1 + lift)
    weeks_to_clear = remaining_stock / projected_weekly_units
    margin_per_unit = new_price - sku["unit_cost"]
    est_4wk_margin = margin_per_unit * min(projected_weekly_units * 4, remaining_stock)
    results.append({"markdown_pct": pct, "new_price": round(new_price, 2),
                     "projected_weekly_units": round(projected_weekly_units, 1),
                     "weeks_to_clear": round(weeks_to_clear, 1),
                     "margin_per_unit": round(margin_per_unit, 2),
                     "est_4wk_margin": round(est_4wk_margin, 2)})

df = pd.DataFrame(results)
print(f"SKU: {sku['sku_id']} | cost {sku['unit_cost']} | price {sku['unit_retail_price']}")
print(df.to_string(index=False))
