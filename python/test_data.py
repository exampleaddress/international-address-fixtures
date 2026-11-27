import json
from pathlib import Path

from jsonschema import Draft202012Validator

from fixtures import load_fixtures


def test_data_contract():
    schema = json.loads((Path(__file__).resolve().parents[1] / "data/schema.json").read_text())
    Draft202012Validator.check_schema(schema)
    cases = load_fixtures()
    Draft202012Validator(schema).validate(cases)
    assert len({case["id"] for case in cases}) == len(cases)


def test_schema_rejects_invalid_address_lines():
    schema = json.loads((Path(__file__).resolve().parents[1] / "data/schema.json").read_text())
    validator = Draft202012Validator(schema)
    case = load_fixtures("AD")[0]
    for lines in (case["input"]["addressLines"], case["expectedDomesticLines"]):
        original = lines[0]
        for invalid in ("", " \t ", "first\nsecond", "first\r", "first\u2028second"):
            lines[0] = invalid
            assert not validator.is_valid([case])
        lines[0] = original


def test_schema_rejects_country_code_with_trailing_newline():
    schema = json.loads((Path(__file__).resolve().parents[1] / "data/schema.json").read_text())
    case = load_fixtures("US")[0]
    case["countryCode"] = "US\n"
    assert not Draft202012Validator(schema).is_valid([case])
