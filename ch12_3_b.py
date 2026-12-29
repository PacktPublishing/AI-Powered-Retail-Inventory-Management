import pandas as pd

emails = pd.read_csv("data/fact_supplier_communication_emails.csv")

def keyword_risk(text):
    t = text.lower()
    if any(k in t for k in ["halted production", "urgent: disruption", "regret to inform"]):
        return "High"
    if any(k in t for k in ["quality deviation", "defect", "holding the affected batch"]):
        return "High"
    if any(k in t for k in ["delay", "capacity", "price revision", "cap incoming order"]):
        return "Medium"
    return "Low"

emails["keyword_pred"] = emails["raw_email_text"].apply(keyword_risk)
acc = (emails["keyword_pred"] == emails["true_risk_label"]).mean()
print(f"Keyword stand-in accuracy: {acc:.1%}")
print(pd.crosstab(emails["true_risk_label"], emails["keyword_pred"]))
