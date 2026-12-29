import pandas as pd

store = pd.read_csv("data/dim_store.csv")
item = pd.read_csv("data/dim_item.csv")

print("Store network:")
print(store["channel"].value_counts())
print("\nFormat mix (stores only):")
print(store[store["channel"] == "Store"]["format"].value_counts())
print("\nRegions covered:", store["region"].nunique())
print("\nSKU count:", len(item), "| Departments:", item["department"].nunique(),
      "| Categories:", item["category"].nunique())
