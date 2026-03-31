"""Tariff definitions and calculations."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

import pandas as pd
import yaml


@dataclass
class TimeSlot:
    """Time slot definition for fixed tariffs."""

    name: str  # e.g., "punta", "llano", "valle"
    price_eur_kwh: float
    hours: list[int]  # Hours of the day (0-23)


class Tariff(ABC):
    """Base class for electricity tariffs."""

    def __init__(self, name: str, surplus_price_eur_kwh: float = 0.05):
        self.name = name
        self.surplus_price_eur_kwh = surplus_price_eur_kwh  # Price for surplus energy

    @abstractmethod
    def get_price(self, dt: pd.Timestamp) -> float:
        """Get price in EUR/kWh for a given datetime."""
        pass

    def calculate_cost(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Calculate costs for a DataFrame with consumption and generation.

        Args:
            df: DataFrame with columns 'consumption_kwh' and 'generation_kwh'

        Returns:
            DataFrame with added columns for costs and savings
        """
        result = df.copy()

        # Calculate self-consumed energy (min of generation and consumption)
        result["self_consumed_kwh"] = result[["generation_kwh", "consumption_kwh"]].min(axis=1)

        # Grid consumption (what we need to buy from grid)
        result["grid_consumption_kwh"] = result["consumption_kwh"] - result["self_consumed_kwh"]

        # Surplus (what we sell to grid)
        result["surplus_kwh"] = result["generation_kwh"] - result["self_consumed_kwh"]

        # Get prices for each hour
        result["price_eur_kwh"] = result.index.map(self.get_price)

        # Costs
        result["grid_cost_eur"] = result["grid_consumption_kwh"] * result["price_eur_kwh"]
        result["surplus_income_eur"] = result["surplus_kwh"] * self.surplus_price_eur_kwh

        # Net cost
        result["net_cost_eur"] = result["grid_cost_eur"] - result["surplus_income_eur"]

        # Cost without solar (for comparison)
        result["cost_without_solar_eur"] = result["consumption_kwh"] * result["price_eur_kwh"]

        # Savings
        result["savings_eur"] = result["cost_without_solar_eur"] - result["net_cost_eur"]

        return result


class FixedTariff(Tariff):
    """Fixed price tariff with time slots (e.g., 2.0TD)."""

    def __init__(
        self,
        name: str,
        slots: list[TimeSlot],
        surplus_price_eur_kwh: float = 0.05,
        weekend_is_valle: bool = True,
    ):
        super().__init__(name, surplus_price_eur_kwh)
        self.slots = slots
        self.weekend_is_valle = weekend_is_valle

        # Build hour -> price mapping
        self._hour_prices: dict[int, float] = {}
        self._valle_price: float = 0.0

        for slot in slots:
            for hour in slot.hours:
                self._hour_prices[hour] = slot.price_eur_kwh
            if slot.name == "valle":
                self._valle_price = slot.price_eur_kwh

    def get_price(self, dt: pd.Timestamp) -> float:
        """Get price based on hour and day of week."""
        # Weekend = valle price (if configured)
        if self.weekend_is_valle and dt.dayofweek >= 5:
            return self._valle_price

        return self._hour_prices.get(dt.hour, 0.0)


class IndexedTariff(Tariff):
    """Indexed tariff (PVPC or similar) with hourly prices."""

    def __init__(
        self,
        name: str,
        hourly_prices: pd.Series,
        surplus_price_eur_kwh: float = 0.05,
    ):
        """
        Args:
            name: Tariff name
            hourly_prices: Series with datetime index and price in EUR/kWh
            surplus_price_eur_kwh: Price for surplus energy
        """
        super().__init__(name, surplus_price_eur_kwh)
        self.hourly_prices = hourly_prices

    def get_price(self, dt: pd.Timestamp) -> float:
        """Get price from hourly prices series."""
        try:
            return self.hourly_prices.loc[dt]
        except KeyError:
            # If exact datetime not found, return mean price as fallback
            return self.hourly_prices.mean()


def load_tariffs(filepath: Path | str = "data/tariffs/tariffs.yaml") -> dict[str, Tariff]:
    """
    Load tariff definitions from YAML file.

    Returns:
        Dictionary of tariff name -> Tariff object
    """
    with open(filepath) as f:
        config = yaml.safe_load(f)

    tariffs = {}

    for tariff_config in config.get("tariffs", []):
        name = tariff_config["name"]
        tariff_type = tariff_config["type"]
        surplus_price = tariff_config.get("surplus_price_eur_kwh", 0.05)

        if tariff_type == "fixed":
            slots = []
            for slot_config in tariff_config["slots"]:
                slots.append(TimeSlot(
                    name=slot_config["name"],
                    price_eur_kwh=slot_config["price_eur_kwh"],
                    hours=slot_config["hours"],
                ))

            tariffs[name] = FixedTariff(
                name=name,
                slots=slots,
                surplus_price_eur_kwh=surplus_price,
                weekend_is_valle=tariff_config.get("weekend_is_valle", True),
            )

    return tariffs
