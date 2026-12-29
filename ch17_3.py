import pandas as pd

item = pd.read_csv("data/dim_item.csv")
print("Brightway internal item_master schema:")
print(item.dtypes)
print(item.iloc[0].to_dict())
