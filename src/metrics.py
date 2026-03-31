"""Energy metrics calculations for self-consumption analysis."""

import pandas as pd
from dataclasses import dataclass


@dataclass
class SelfConsumptionMetrics:
    """Metrics for self-consumption analysis."""

    # Energy totals (kWh)
    total_generation_kwh: float
    total_consumption_kwh: float
    total_self_consumed_kwh: float
    total_grid_consumption_kwh: float
    total_surplus_kwh: float

    # Percentages
    self_consumption_rate: float  # % of generation that is self-consumed
    self_sufficiency_rate: float  # % of consumption covered by solar
    grid_dependency_rate: float  # % of consumption from grid

    def __repr__(self) -> str:
        return (
            f"SelfConsumptionMetrics(\n"
            f"  Generation: {self.total_generation_kwh:.1f} kWh\n"
            f"  Consumption: {self.total_consumption_kwh:.1f} kWh\n"
            f"  Self-consumed: {self.total_self_consumed_kwh:.1f} kWh\n"
            f"  From grid: {self.total_grid_consumption_kwh:.1f} kWh\n"
            f"  Surplus: {self.total_surplus_kwh:.1f} kWh\n"
            f"  Self-consumption rate: {self.self_consumption_rate:.1%}\n"
            f"  Self-sufficiency rate: {self.self_sufficiency_rate:.1%}\n"
            f"  Grid dependency: {self.grid_dependency_rate:.1%}\n"
            f")"
        )


def calculate_self_consumption_metrics(df: pd.DataFrame) -> SelfConsumptionMetrics:
    """
    Calculate self-consumption metrics from energy data.

    Args:
        df: DataFrame with columns 'generation_kwh' and 'consumption_kwh'

    Returns:
        SelfConsumptionMetrics object with calculated values
    """
    # Calculate self-consumed energy for each hour
    self_consumed = df[["generation_kwh", "consumption_kwh"]].min(axis=1)

    # Totals
    total_generation = df["generation_kwh"].sum()
    total_consumption = df["consumption_kwh"].sum()
    total_self_consumed = self_consumed.sum()
    total_grid_consumption = total_consumption - total_self_consumed
    total_surplus = total_generation - total_self_consumed

    # Rates (handle division by zero)
    self_consumption_rate = (
        total_self_consumed / total_generation if total_generation > 0 else 0.0
    )
    self_sufficiency_rate = (
        total_self_consumed / total_consumption if total_consumption > 0 else 0.0
    )
    grid_dependency_rate = (
        total_grid_consumption / total_consumption if total_consumption > 0 else 1.0
    )

    return SelfConsumptionMetrics(
        total_generation_kwh=total_generation,
        total_consumption_kwh=total_consumption,
        total_self_consumed_kwh=total_self_consumed,
        total_grid_consumption_kwh=total_grid_consumption,
        total_surplus_kwh=total_surplus,
        self_consumption_rate=self_consumption_rate,
        self_sufficiency_rate=self_sufficiency_rate,
        grid_dependency_rate=grid_dependency_rate,
    )


def add_time_features(df: pd.DataFrame) -> pd.DataFrame:
    """Add time-based features for analysis."""
    result = df.copy()
    result["hour"] = result.index.hour
    result["day_of_week"] = result.index.dayofweek
    result["month"] = result.index.month
    result["is_weekend"] = result["day_of_week"] >= 5
    return result


def aggregate_by_period(
    df: pd.DataFrame,
    period: str = "D",
) -> pd.DataFrame:
    """
    Aggregate energy data by period.

    Args:
        df: DataFrame with energy data
        period: Pandas period string ('D' for daily, 'W' for weekly, 'M' for monthly)

    Returns:
        Aggregated DataFrame
    """
    return df.resample(period).sum()
