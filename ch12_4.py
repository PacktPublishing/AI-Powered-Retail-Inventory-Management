import pandas as pd, re

inv = pd.read_csv("data/fact_sample_supplier_invoices_raw.csv")

def parse_invoice(text):
    lines = re.findall(r"(SKU\d+)\s*\|.*?\|\s*Qty:\s*(\d+)\s*\|\s*Rate:\s*([\d.]+)\s*\|\s*Amount:\s*([\d.]+)", text)
    total_match = re.search(r"TOTAL AMOUNT:\s*([\d.]+)", text)
    parsed = [{"sku_id": s, "qty": int(q), "rate": float(r), "amount": float(a)} for s, q, r, a in lines]
    stated_total = float(total_match.group(1)) if total_match else None
    return parsed, stated_total

results = []
for _, row in inv.iterrows():
    parsed, stated_total = parse_invoice(row["raw_invoice_text"])
    computed_total = sum(l["amount"] for l in parsed)
    results.append({"invoice_id": row["invoice_id"], "n_lines_extracted": len(parsed),
                     "stated_total": stated_total, "computed_total": round(computed_total, 2),
                     "mismatch": abs(computed_total - stated_total) > 0.01})

res_df = pd.DataFrame(results)
print(f"Invoices processed: {len(res_df)}")
print(f"Invoices where computed total matches stated total: {(~res_df['mismatch']).sum()} / {len(res_df)}")
