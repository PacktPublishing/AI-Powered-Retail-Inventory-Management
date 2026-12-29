import pandas as pd

ret = pd.read_csv("data/fact_returns.csv")
item = pd.read_csv("data/dim_item.csv")
ret = ret.merge(item[["sku_id", "category"]], on="sku_id")

summary = ret.groupby("category")["return_reason_text"].agg(
    wrong_size_rows=lambda s: (s == "Wrong size ordered by customer").sum(),
    total_returns="count",
)
summary["wrong_size_rate_pct"] = (summary["wrong_size_rows"] / summary["total_returns"] * 100).round(2)
print(summary.sort_values("wrong_size_rate_pct", ascending=False))