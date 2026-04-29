from pathlib import Path
import json

#Carrega o JSON

def loadJSON(filename):
    base_path = Path(__file__).resolve().parent
    file_path = base_path / "JSON" / filename
    if file_path.stat().st_size == 0:
        return None
    else:
        with open(file_path, 'r', encoding='utf-8') as json_file:
            return json.load(json_file)

def saveJSON(filename, data):
    base_path = Path(__file__).resolve().parent
    file_path = base_path / "JSON" / filename
    with open(file_path, 'w', encoding='utf-8') as json_file:
        json.dump(data, json_file, indent=4)
