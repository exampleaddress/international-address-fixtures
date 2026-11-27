import json
from pathlib import Path


def load_fixtures(country=None):
    path = Path(__file__).resolve().parents[1] / "data" / "fixtures.json"
    cases = json.loads(path.read_text(encoding="utf-8"))
    return [case for case in cases if country is None or case["countryCode"] == country.upper()]
