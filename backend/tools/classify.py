def classify_department(text):
    text = text.lower()
    if any(k in text for k in ["payment", "refund", "billing", "charged", "subscription"]):
        return "Billing"
    if any(k in text for k in ["crash", "error", "bug", "login", "locked", "export"]):
        return "Technical"
    if any(k in text for k in ["pricing", "cost", "enterprise", "users"]):
        return "Sales"
    return "General"
