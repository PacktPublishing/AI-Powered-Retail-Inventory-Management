import pandas as pd, numpy as np
from statsmodels.tsa.holtwinters import ExponentialSmoothing

sales = pd.read_csv("data/fact_sales_sku_company_daily.csv", parse_dates=["date"])
sku_id = "SKU000044"
s = sales[sales["sku_id"] == sku_id].sort_values("date").set_index("date")["units_sold"]

train, test = s.iloc[:-30], s.iloc[-30:]   # last 30 days held out for backtesting
print(test.tail(5))

naive_pred = np.tile(train.iloc[-7:].values, 5)[:30]          # seasonal naive
ma_pred = np.full(30, train.iloc[-7:].mean())                  # 7-day moving average
hw = ExponentialSmoothing(train, trend="add", seasonal="add", seasonal_periods=7).fit()
hw_pred = hw.forecast(30).values                               # Holt-Winters, weekly seasonality

def wape(actual, pred): return np.abs(actual - pred).sum() / np.abs(actual).sum()
def mape(actual, pred): return np.mean(np.abs((actual - pred) / actual.replace(0, np.nan)))
def bias(actual, pred): return (pred - actual).mean()

for name, pred in [("Seasonal naive", naive_pred), ("7-day moving avg", ma_pred), ("Holt-Winters", hw_pred)]:
    print(f"{name:18s} WAPE={wape(test, pred):.1%}  MAPE={mape(test, pred):.1%}  Bias={bias(test, pred):+.1f} units/day")

