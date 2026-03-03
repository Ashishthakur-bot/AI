import json

FILE = "data/nova_memory.json"

def save_memory(key, value):
    try:
        data = json.load(open(FILE))
    except:
        data = {}

    data[key] = value
    json.dump(data, open(FILE, "w"), indent=4)