"""Solar self-consumption analysis package."""

from .data_loader import load_generation, load_consumption, load_energy_data
from .tariffs import load_tariffs, Tariff, IndexedTariff, FixedTariff
from .metrics import calculate_self_consumption_metrics

__all__ = [
    "load_generation",
    "load_consumption",
    "load_energy_data",
    "load_tariffs",
    "Tariff",
    "IndexedTariff",
    "FixedTariff",
    "calculate_self_consumption_metrics",
]
