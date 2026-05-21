import json
import os

def read_config(env="dev"):
    file_path = os.path.join(os.path.dirname(__file__), f"{env}.json")

    with open(file_path) as file:
        data = json.load(file)

    return data