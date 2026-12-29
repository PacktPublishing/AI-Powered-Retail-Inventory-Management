import pandas as pd, numpy as np
from statsmodels.tsa.holtwinters import ExponentialSmoothing

sales = pd.read_csv("data/fact_sales_sku_company_daily.csv", parse_dates=["date"])
sku_id = "SKU000044"
s = sales[sales["sku_id"] == sku_id].sort_values("date").set_index("date")["units_sold"]

train, test = s.iloc[:-30], s.iloc[-30:]   # last 30 days held out for backtesting

naive_pred = np.tile(train.iloc[-7:].values, 5)[:30]          # seasonal naive
ma_pred = np.full(30, train.iloc[-7:].mean())                  # 7-day moving average
hw = ExponentialSmoothing(train, trend="add", seasonal="add", seasonal_periods=7).fit()
hw_pred = hw.forecast(30).values                               # Holt-Winters, weekly seasonality

forecasts = pd.DataFrame({"actual": test.values, "seasonal_naive": naive_pred,
                          "moving_avg_7d": ma_pred, "holt_winters": hw_pred}, index=test.index).round(1)
print(len(train), len(test))
print(forecasts.head())