import sqlite3, pandas as pd

conn = sqlite3.connect(":memory:")
pd.read_csv("data/bridge_store_assortment.csv").to_sql("assortment", conn, index=False)
pd.read_csv("data/dim_item.csv").to_sql("items", conn, index=False)
pd.read_csv("data/dim_store.csv").to_sql("stores", conn, index=False)

query = '''
SELECT s.store_id, s.region, s.city, a.sku_id, a.min_stock_units, a.store_avg_daily_units
FROM assortment a
JOIN stores s ON a.store_id = s.store_id
JOIN items i ON a.sku_id = i.sku_id
WHERE s.region = 'East' AND i.category = 'Beverages'
ORDER BY a.min_stock_units DESC
LIMIT 5
'''
print(pd.read_sql(query, conn).to_string(index=False))
