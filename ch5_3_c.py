import pandas as pd

raw = pd.read_csv("data/fact_item_raw_descriptions_for_extraction.csv")

# results: one dict per row, produced by Claude reading raw_vendor_text directly
# (this is what you get back after uploading the file and running the extraction
# prompt in Claude — paste Claude's own output here as this list)
results = [
    {"sku_id": "SKU001470", "color": "Beige", "size": "28", "material": "Leather"},
    {"sku_id": "SKU002166", "color": "Maroon", "size": "M", "material": "Synthetic"},
    {"sku_id": "SKU000272", "color": "Maroon", "size": "M", "material": "Leather"},
    {"sku_id": "SKU002081", "color": "Maroon", "size": "XXL", "material": "Rayon"},
    {"sku_id": "SKU001269", "color": "Blue", "size": "28", "material": "Synthetic"},
    {"sku_id": "SKU001829", "color": "White", "size": "M", "material": "Rayon"},
    {"sku_id": "SKU000812", "color": "Blue", "size": "S", "material": "Synthetic"},
    {"sku_id": "SKU000026", "color": "Blue", "size": "XXL", "material": "Cotton-Poly Blend"},
    {"sku_id": "SKU000791", "color": "Beige", "size": "One Size", "material": "Leather"},
    {"sku_id": "SKU001131", "color": "Maroon", "size": "M", "material": "Rayon"},
    # ... one dict per row in the file, same shape
]

extracted_df = pd.DataFrame(results).merge(
    raw[["sku_id", "true_color", "true_size", "true_material"]], on="sku_id")

def norm(s):
    return str(s).strip().lower() if pd.notna(s) else None

color_acc = (extracted_df["color"].apply(norm) == extracted_df["true_color"].apply(norm)).mean()
size_acc = (extracted_df["size"].apply(norm) == extracted_df["true_size"].apply(norm)).mean()
material_acc = (extracted_df["material"].apply(norm) == extracted_df["true_material"].apply(norm)).mean()
print(f"Color accuracy: {color_acc:.1%} | Size accuracy: {size_acc:.1%} | Material accuracy: {material_acc:.1%}")