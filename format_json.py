import json
import os

files = os.listdir("jsons")

for file in files:
    if file.endswith(".json"):
        path = f"jsons/{file}"

        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)

        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

print("All JSON files formatted successfully!")