import unittest

from converters import UsdCnyConverter, UsdEurConverter, UsdGbpConverter, UsdRubConverter
from converters.currency_converter import ExchangeRateProvider


class FakeExchangeRateProvider(ExchangeRateProvider):
    def __init__(self, rates):
        self._rates = rates

    def get_rates(self):
        return self._rates


class CurrencyConverterTests(unittest.TestCase):
    def setUp(self):
        self.provider = FakeExchangeRateProvider(
            {
                "RUB": 90.0,
                "EUR": 0.92,
                "GBP": 0.78,
                "CNY": 7.2,
            }
        )

    def test_usd_to_rub_conversion(self):
        converter = UsdRubConverter(self.provider)
        self.assertEqual(converter.convert(10), 900.0)

    def test_usd_to_eur_conversion(self):
        converter = UsdEurConverter(self.provider)
        self.assertAlmostEqual(converter.convert(10), 9.2)

    def test_usd_to_gbp_conversion(self):
        converter = UsdGbpConverter(self.provider)
        self.assertAlmostEqual(converter.convert(10), 7.8)

    def test_usd_to_cny_conversion(self):
        converter = UsdCnyConverter(self.provider)
        self.assertEqual(converter.convert(10), 72.0)


if __name__ == "__main__":
    unittest.main()
