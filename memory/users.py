import json

FILE = "data/users.json"

def identify(name):
    users = json.load(open(FILE))
    return users.get(name, "guest")