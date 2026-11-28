import json
from pathlib import Path


DATA_DIR = Path(__file__).resolve().parents[1] / "test_data"


def load_test_data(filename):
    with (DATA_DIR / filename).open(encoding="utf-8") as file:
        return json.load(file)