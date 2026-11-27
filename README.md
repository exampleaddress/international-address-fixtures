# International address fixtures

Test a formatter with 14 examples from 13 countries and territories. Each case pairs structured input with the expected domestic display lines for one institution. For example, the US case expects the last line to be `Cambridge, MA 02138`. Converting the ZIP Code to a number would lose its leading zero.

Explore more country-specific address formats in the [ExampleAddress country guides](https://exampleaddress.com/countries/).

## Run the examples

From the repository root, run the Node.js example with Node 18 or later. It uses the built-in test runner and has no package dependencies.

```sh
node --test node/formatter.test.mjs
```

For Python, create a virtual environment and run the formatter and dataset checks.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r python/requirements.txt
.venv/bin/python -m pytest -q python
```

Both examples read [the same JSON](data/fixtures.json). Replace the example formatter call with your own and compare the resulting array with `expectedDomesticLines`, preserving spaces and Unicode. To load the US fixtures, run either command from the repository root.

```sh
python3 -c 'from python.fixtures import load_fixtures; print(load_fixtures("US")[0]["id"])'
node --input-type=module -e 'import { loadFixtures } from "./node/fixtures.mjs"; console.log(loadFixtures("US")[0].id)'
```

Both commands print `us-harvard-massachusetts-hall`. TypeScript declarations accompany the Node loader.

For an address formatter built with the [worker.md pattern](https://worker.md/), pass one case’s `countryCode`, `variant`, and `input` to the worker. Keep `expectedDomesticLines` in the test runner and compare it with the returned lines.

## Coverage

| Cases | What to check |
|---|---|
| Andorra, Luxembourg | AD is part of the stored postcode. The Luxembourg example adds L- when displaying it. |
| Antigua and Barbuda, Angola | A null postcode produces no extra line. The Angola case also preserves a neighborhood line. |
| Austria, Poland, Slovakia | Unicode street names, hyphenated codes, and spacing between postcode and city. |
| Australia, United States | Region placement, comma handling, and a leading-zero ZIP Code. |
| Egypt | Arabic text in logical character order. The museum supplies the location without a postcode. |
| Netherlands, Sri Lanka | Uppercase city with a spaced alphanumeric postcode, and a five-digit postcode beginning with two zeroes. |
| Taiwan | Chinese and English renderings of the same library place the recipient differently. The Chinese case keeps the published address together on one line. |

## Reading a fixture

The [JSON Schema](data/schema.json) describes the fields. Each input requires `recipient`, `addressLines`, `locality`, `region`, and `postalCode`. Use `null` for an unavailable region or postcode. Store supplied postcodes as strings to preserve leading zeroes. The expected array includes the recipient and omits the destination-country line. Spacing, capitalization, and line breaks describe the project's chosen rendering for that case. Other valid renderings can exist.

The expected layout comes from the project's curated display data. These examples cover individual institutions and have not been delivery-tested. The example formatters demonstrate only the cases listed here.

## License

The code, examples, tests, TypeScript declarations, JSON Schema and README use the [MIT License](LICENSE). ExampleAddress dedicates its rights in `data/fixtures.json` to the public domain under [CC0 1.0 Universal](LICENSE-DATA). See the [third-party notice](NOTICE.md) for the Taiwan examples. Third-party rights remain with their holders.
