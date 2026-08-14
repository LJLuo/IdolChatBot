import json
import os
from .idol import Idol


def load_idols(directory="data/idols"):
    idols = {}

    for filename in os.listdir(directory):
        if filename.endswith(".json"):
            path = os.path.join(directory, filename)
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)

            name = data["name"]
            idols[name] = Idol(name, data)

    return idols
