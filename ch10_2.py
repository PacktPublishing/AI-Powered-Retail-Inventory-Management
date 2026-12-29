import pandas as pd

transfers = pd.read_csv("data/fact_store_transfers.csv")
print(transfers["reason"].value_counts())
