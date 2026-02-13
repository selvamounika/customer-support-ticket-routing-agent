import re
def assign_priority(task):
    text=text.lower()
    if any(k in text for k in ["urgent","immediately","as soon as possible","critical","emergency"]):
        return "High"
    if any (k in text for k in ["error","issue","crash","bug"]):
        return "Medium"
    return "Low"

