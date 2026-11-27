import { readFileSync } from 'node:fs';

export function loadFixtures(country) {
  const url = new URL('../data/fixtures.json', import.meta.url);
  const cases = JSON.parse(readFileSync(url, 'utf8'));
  return country == null ? cases : cases.filter(c => c.countryCode === country.toUpperCase());
}
