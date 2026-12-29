import pandas as pd, numpy as np

item = pd.read_csv("data/dim_item.csv")
sales = pd.read_csv("data/fact_sales_sku_company_daily.csv", parse_dates=["date"])

z_class = item[item["xyz_class"] == "Z"]
print(f"{len(z_class)} Z-class (intermittent) SKUs out of {len(item)} total")

sku_id = z_class["sku_id"].iloc[0]
s = sales[sales["sku_id"] == sku_id].sort_values("date").set_index("date")["units_sold"]
zero_day_pct = (s == 0).mean()
print(f"SKU {sku_id}: {zero_day_pct:.1%} of days have zero sales, mean when nonzero: {s[s>0].mean():.1f}")

def croston(ts, alpha=0.1):
    ts = np.asarray(ts, dtype=float)
    nonzero_idx = np.flatnonzero(ts > 0)
    if len(nonzero_idx) < 2:
        return np.full(len(ts), ts.mean())
    intervals = np.diff(nonzero_idx, prepend=nonzero_idx[0])
    sizes = ts[nonzero_idx]
    z, p = sizes[0], max(intervals[0], 1)
    forecast = np.zeros(len(ts))
    j = 0
    for t in range(len(ts)):
        if j < len(nonzero_idx) and t == nonzero_idx[j]:
            z = alpha * sizes[j] + (1 - alpha) * z
            p = alpha * max(intervals[j], 1) + (1 - alpha) * p
            j = min(j + 1, len(nonzero_idx) - 1)
        forecast[t] = z / p
    return forecast

train, test = s.iloc[:-30].values, s.iloc[-30:].values
croston_pred = np.full(30, croston(train)[-1])
naive_pred = np.full(30, train[train > 0].mean() * (1 - zero_day_pct))

def wape(a, p): return np.abs(a - p).sum() / max(np.abs(a).sum(), 1)
print(f"Naive (unconditional mean) WAPE: {wape(test, naive_pred):.1%}")
print(f"Croston's method WAPE: {wape(test, croston_pred):.1%}")