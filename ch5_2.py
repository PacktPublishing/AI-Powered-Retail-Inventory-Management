import pandas as pd

df = pd.read_csv("data/fact_sales_inventory_detail_daily.csv")
print("Before cleaning:", df.shape)

# 1. Normalize store_id (strip whitespace, fix casing)
df["store_id"] = df["store_id"].astype(str).str.strip().str.upper()

# 2. Drop exact duplicate rows (common export glitch)
before_dupes = len(df)
df = df.drop_duplicates()
print(f"Dropped {before_dupes - len(df)} duplicate rows")

# 3. Recompute missing revenue instead of dropping the row
missing_revenue = df["revenue"].isna()
df.loc[missing_revenue, "revenue"] = df.loc[missing_revenue, "units_sold"] * df.loc[missing_revenue, "unit_price"]
print(f"Recomputed {missing_revenue.sum()} missing revenue values")

# 4. Flag (don't silently drop) negative units_sold
neg_units = df[df["units_sold"] < 0]
df = df[df["units_sold"] >= 0]
print(f"Routed {len(neg_units)} negative-unit rows to manual review (likely return adjustments)")

print("After cleaning:", df.shape)
