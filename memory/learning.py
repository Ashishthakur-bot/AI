import json

FILE = "data/learning.json"

def learn(user, command):
    try:
        data = json.load(open(FILE))
    except:
        data = {}

    if user not in data:
        data[user] = []

    data[user].append(command)
    json.dump(data, open(FILE,"w"), indent=4)