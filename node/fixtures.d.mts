export interface AddressFixture {
  id: string;
  countryCode: string;
  variant: string;
  purpose: string;
  input: {
    recipient: string;
    addressLines: string[];
    locality: string;
    region: string | null;
    postalCode: string | null;
  };
  expectedDomesticLines: string[];
}
export function loadFixtures(country?: string): AddressFixture[];
