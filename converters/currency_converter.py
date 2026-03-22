from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Mapping

import requests


class ExchangeRateProvider(ABC):
    @abstractmethod
    def get_rates(self) -> Mapping[str, float]:
        """Return exchange rates for USD base currency."""


@dataclass(slots=True)
class ApiExchangeRateProvider(ExchangeRateProvider):
    api_url: str = "https://api.exchangerate-api.com/v4/latest/USD"
    timeout: int = 5

    def get_rates(self) -> Mapping[str, float]:
        response = requests.get(self.api_url, timeout=self.timeout)
        response.raise_for_status()

        payload = response.json()
        rates = payload.get("rates")
        if not isinstance(rates, dict):
            raise ValueError("Response does not contain exchange rates.")

        return rates


class CurrencyConverter:
    def __init__(self, target_currency: str, rate_provider: ExchangeRateProvider | None = None):
        self._target_currency = target_currency
        self._rate_provider = rate_provider or ApiExchangeRateProvider()

    @property
    def target_currency(self) -> str:
        return self._target_currency

    def convert(self, amount: float) -> float:
        rates = self._rate_provider.get_rates()
        try:
            rate = rates[self.target_currency]
        except KeyError as error:
            raise ValueError(f"Rate for {self.target_currency} is unavailable.") from error

        return amount * rate
