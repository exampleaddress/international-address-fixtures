import pytest
from fixtures import load_fixtures


def format_example(country, variant, address):
    recipient = address["recipient"]
    street = address["addressLines"]
    city = address["locality"]
    code = address["postalCode"]
    if country == "TW" and variant == "zh":
        return ["".join([code, city, *street]), recipient]
    if code is None:
        last = city
    elif country == "US":
        last = f"{city}, {address['region']} {code}"
    elif country == "AU":
        last = f"{city} {address['region']} {code}"
    elif country in ("LK", "TW"):
        last = f"{city} {code}"
    elif country == "LU":
        last = f"L-{code} {city}"
    elif country == "NL":
        last = f"{code}  {city.upper()}"
    elif country == "SK":
        last = f"{code}  {city}"
    else:
        last = f"{code} {city}"
    return [recipient, *street, last]


@pytest.mark.parametrize("case", load_fixtures(), ids=lambda case: case["id"])
def test_formatter(case):
    assert format_example(case["countryCode"], case["variant"], case["input"]) == case["expectedDomesticLines"]
