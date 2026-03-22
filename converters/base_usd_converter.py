from __future__ import annotations

from converters.currency_converter import CurrencyConverter, ExchangeRateProvider


class BaseUsdConverter(CurrencyConverter):
    TARGET_CURRENCY: str = ""

    def __init__(self, rate_provider: ExchangeRateProvider | None = None):
        if not self.TARGET_CURRENCY:
            raise ValueError("TARGET_CURRENCY must be defined in subclasses.")
        super().__init__(self.TARGET_CURRENCY, rate_provider)
