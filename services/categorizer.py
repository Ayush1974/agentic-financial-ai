
def categorize(desc):
    desc = desc.lower()
    if "amazon" in desc:
        return "Shopping"
    if "swiggy" in desc or "food" in desc:
        return "Food"
    if "uber" in desc:
        return "Transport"
    if "bill" in desc:
        return "Utilities"
    if "salary" in desc:
        return "Income"
    return "Other"
