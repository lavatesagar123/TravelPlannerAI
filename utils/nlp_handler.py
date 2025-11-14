import re

def parse_user_query(query):
    days = re.search(r"(\d+)\s*day", query, re.IGNORECASE)
    budget = re.search(r"₹(\d+)|\b(\d+)\s*rupee|\bunder\s*(\d+)", query, re.IGNORECASE)
    location = re.search(r"to\s+([A-Za-z ]+)", query, re.IGNORECASE)

    # Extract days
    d = int(days.group(1)) if days else 3

    # Extract budget (first captured numeric group)
    b = None
    if budget:
        for g in budget.groups():
            if g:
                b = int(g); break
    if b is None:
        b = 20000

    loc = location.group(1).strip().title() if location else "Goa"
    return {"days": d, "budget": b, "location": loc}
