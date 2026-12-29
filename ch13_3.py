import pandas as pd

sc = pd.read_csv("data/fact_shrink_cycle_counts.csv")
item = pd.read_csv("data/dim_item.csv")
sc = sc.merge(item[["sku_id", "category"]], on="sku_id")

summary = sc.groupby("category")["shrink_reason"].agg(
    theft_rows=lambda s: (s == "Theft suspected").sum(),
    total_rows="count",
)
summary["theft_rate_pct"] = (summary["theft_rows"] / summary["total_rows"] * 100).round(2)
print(summary.sort_values("theft_rows", ascending=False))