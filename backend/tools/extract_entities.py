import re
def extract_entities(text):
    entities={}
    error = re.findall(r"[A-Z]{2,5}-\d+", text)
    if error:
        entities["error_code"] = error[0]
    if "export" in text.lower():
        entities["feature"] = "export"
    if "subscription" in text.lower():
        entities["product"] = "Subscription"
    return entities



