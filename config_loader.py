import json

def load_config(filename):
    with open(filename, "r", encoding="utf-8") as file:
        configs = json.load(file)
    return configs
