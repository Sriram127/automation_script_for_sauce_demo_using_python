import json
from pathlib import Path

def read_json(file_name):
    base_path = Path(__file__).parent.parent
    file_path = base_path / "Data" / file_name

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)