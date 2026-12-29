import pandas as pd
import numpy as np
import torch

from chronos import ChronosPipeline
from nixtla import NixtlaClient


# ============================================================
# 1. LOAD DATA
# ============================================================

sales = pd.read_csv(
    "data/fact_sales_sku_company_daily.csv",
    parse_dates=["date"]
)

sku_id = "SKU000044"

s = (
    sales[sales["sku_id"] == sku_id]
    .sort_values("date")
    .set_index("date")["units_sold"]
)

# Last 30 days held out for backtesting
train = s.iloc[:-30]
test = s.iloc[-30:]


# ============================================================
# 2. CHRONOS
# ============================================================

print("Running Chronos...")

pipeline = ChronosPipeline.from_pretrained(
    "amazon/chronos-t5-small",
    dtype=torch.float32
)

context = torch.tensor(
    train.values,
    dtype=torch.float32
)

forecast = pipeline.predict(
    context,
    prediction_length=30
)

chronos_pred = np.median(
    forecast[0].numpy(),
    axis=0
)

print("Chronos completed.")


# ============================================================
# 3. TIMEGPT
# ============================================================

print("Running TimeGPT...")

# IMPORTANT:
# Put your actual API key here AFTER rotating the exposed key.
nixtla_client = NixtlaClient(
    api_key="nixak-abcd"
)

# Prepare dataframe for Nixtla
timegpt_df = (
    train
    .reset_index()
    .rename(
        columns={
            "date": "ds",
            "units_sold": "y"
        }
    )
)

# Add unique ID
timegpt_df["unique_id"] = sku_id

fcst_df = nixtla_client.forecast(
    df=timegpt_df,
    h=30,
    time_col="ds",
    target_col="y",
    id_col="unique_id"
)

timegpt_pred = fcst_df["TimeGPT"].values

print("TimeGPT completed.")


# ============================================================
# 4. DISPLAY FORECASTS
# ============================================================

results = pd.DataFrame({
    "date": test.index,
    "actual": test.values,
    "Chronos": chronos_pred,
    "TimeGPT": timegpt_pred
})

print("\nForecast comparison:")
print(results.to_string(index=False))

# ============================================================
# 5. MODEL EVALUATION
# ============================================================

from sklearn.metrics import mean_absolute_error, mean_squared_error


def evaluate_model(actual, predicted):
    mae = mean_absolute_error(actual, predicted)

    rmse = np.sqrt(
        mean_squared_error(actual, predicted)
    )

    mape = np.mean(
        np.abs((actual - predicted) / actual)
    ) * 100

    wape = (
        np.sum(np.abs(actual - predicted))
        / np.sum(np.abs(actual))
    ) * 100

    return mae, rmse, mape, wape


chronos_metrics = evaluate_model(
    results["actual"],
    results["Chronos"]
)

timegpt_metrics = evaluate_model(
    results["actual"],
    results["TimeGPT"]
)


comparison = pd.DataFrame({
    "Model": ["Chronos", "TimeGPT"],
    "MAE": [
        chronos_metrics[0],
        timegpt_metrics[0]
    ],
    "RMSE": [
        chronos_metrics[1],
        timegpt_metrics[1]
    ],
    "MAPE (%)": [
        chronos_metrics[2],
        timegpt_metrics[2]
    ],
    "WAPE (%)": [
        chronos_metrics[3],
        timegpt_metrics[3]
    ]
})

print("\nModel Performance:")
print(comparison.to_string(index=False))