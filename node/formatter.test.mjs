import assert from 'node:assert/strict';
import test from 'node:test';
import { loadFixtures } from './fixtures.mjs';

function formatExample(country, variant, { recipient, addressLines, locality, region, postalCode }) {
  if (country === 'TW' && variant === 'zh') {
    return [[postalCode, locality, ...addressLines].join(''), recipient];
  }
  let last = locality;
  if (postalCode !== null) {
    switch (country) {
      case 'US': last = `${locality}, ${region} ${postalCode}`; break;
      case 'AU': last = `${locality} ${region} ${postalCode}`; break;
      case 'LK':
      case 'TW': last = `${locality} ${postalCode}`; break;
      case 'LU': last = `L-${postalCode} ${locality}`; break;
      case 'NL': last = `${postalCode}  ${locality.toUpperCase()}`; break;
      case 'SK': last = `${postalCode}  ${locality}`; break;
      default: last = `${postalCode} ${locality}`;
    }
  }
  return [recipient, ...addressLines, last];
}

for (const c of loadFixtures()) {
  test(c.id, () => assert.deepEqual(formatExample(c.countryCode, c.variant, c.input), c.expectedDomesticLines));
}
