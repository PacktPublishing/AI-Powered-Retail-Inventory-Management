import pandas as pd

md = pd.read_csv("data/fact_markdown_price_history.csv")
elasticity = md.groupby("markdown_pct")["estimated_sellthrough_lift"].agg(["count", "mean", "std"])
print(elasticity)
