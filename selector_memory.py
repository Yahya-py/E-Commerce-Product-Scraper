import json
import os

DB = "selectors.json"

def load_selectors(domain):
    if os.path.exists(DB):
        with open(DB, "r") as f:
            all_data = json.load(f)
        return all_data.get(domain, {})
    return {}

def save_selectors(domain, selectors):
    data = {}
    if os.path.exists(DB):
        with open(DB, "r") as f:
            data = json.load(f)
    data[domain] = selectors
    with open(DB, "w") as f:
        json.dump(data, f, indent=2)