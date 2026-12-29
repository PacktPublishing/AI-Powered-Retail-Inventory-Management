import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

store = pd.read_csv("data/dim_store.csv")
item = pd.read_csv("data/dim_item.csv")
sales = pd.read_csv("data/fact_sales_store_category_daily.csv")

stores_only = store[store["channel"] == "Store"]
cat_mix = sales.groupby(["store_id", "category"])["units_sold"].sum().unstack(fill_value=0)
cat_mix_share = cat_mix.div(cat_mix.sum(axis=1), axis=0)

features = cat_mix_share.merge(
    stores_only.set_index("store_id")[["sqft"]], left_index=True, right_index=True)
X = StandardScaler().fit_transform(features)

kmeans = KMeans(n_clusters=5, random_state=42, n_init=10).fit(X)
features["cluster"] = kmeans.labels_
features = features.merge(stores_only.set_index("store_id")[["format", "cluster"]].rename(
    columns={"cluster": "existing_cluster_label"}), left_index=True, right_index=True)

print(features.groupby("cluster")["existing_cluster_label"].value_counts().unstack(fill_value=0))
print(features.groupby("cluster")["sqft"].mean())
