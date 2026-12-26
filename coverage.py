import json
import sys
import yaml

with open(sys.argv[1], "r", encoding="utf-8") as fh:
    data = yaml.safe_load(fh) or {}
layers = data.get("layers", [])
total = sum(item.get("strings", 0) for item in layers)
translated = sum(item.get("translated", 0) for item in layers)
ratio = round(translated / total, 4) if total else 0.0
print(json.dumps({"layers": len(layers), "coverage": ratio}, separators=(",", ":")))