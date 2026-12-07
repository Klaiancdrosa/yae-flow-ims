import json
from pathlib import Path

def load_incidents(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as file:
        return json.load(file)