import pandas as pd

sc = pd.read_csv("data/fact_shrink_cycle_counts.csv", parse_dates=["count_date"])
item = pd.read_csv("data/dim_item.csv")
sc = sc.merge(item[["sku_id", "abc_class"]], on="sku_id")

counts_per_combo = sc.groupby(["sku_id", "store_id", "abc_class"]).size().reset_index(name="n_counts")
print(counts_per_combo.groupby("abc_class")["n_counts"].mean())
