"""Data loading utilities for energy consumption and generation data."""

import json
import logging
import pandas as pd
from pathlib import Path
from typing import Optional, Literal
from datetime import datetime

# Configure logger for this module
logger = logging.getLogger(__name__)


def load_generation_pvgis(filepath: Path | str = "data/raw/generation.json") -> pd.DataFrame:
    """
    Load PVGIS solar generation data from JSON format.

    Args:
        filepath: Path to the PVGIS JSON file

    Returns:
        DataFrame with datetime index (UTC) and columns:
            - P: Power output in kW
            - G(i): Irradiance on inclined plane (W/m²)
            - H_sun: Sun height (degrees)
            - T2m: Temperature at 2m (°C)
            - WS10m: Wind speed at 10m (m/s)
            - Int: Internal PVGIS variable
    """
    filepath = Path(filepath)
    logger.info(f"Loading PVGIS generation data from: {filepath}")

    with open(filepath, 'r') as f:
        data = json.load(f)

    # Extract hourly data
    hourly_data = data['outputs']['hourly']
    logger.debug(f"Extracted {len(hourly_data)} hourly records from PVGIS JSON")

    # Create DataFrame
    df = pd.DataFrame(hourly_data)

    # Parse PVGIS timestamp format: YYYYMMDD:HHmm
    df['datetime'] = pd.to_datetime(df['time'], format='%Y%m%d:%H%M', utc=True)

    # Set datetime as index and drop time column
    df = df.set_index('datetime').drop(columns=['time'])

    # Sort by datetime
    df = df.sort_index()

    logger.info(f"Loaded generation data: {len(df)} records from {df.index.min()} to {df.index.max()}")

    return df


def load_consumption_spanish(filepath: Path | str = "data/raw/consumption.csv") -> pd.DataFrame:
    """
    Load consumption data from Spanish format CSV.

    Expected format:
        CUPS;Fecha;Hora;Consumo_kWh;Metodo_obtencion

    Where:
        - Fecha: DD/MM/YYYY
        - Hora: 1-24 (hour 1 = 00:00-01:00, hour 24 = 23:00-00:00)
        - Consumo_kWh: Decimal with comma (Spanish format)

    Args:
        filepath: Path to the consumption CSV file

    Returns:
        DataFrame with datetime index (UTC) and columns:
            - consumption_kwh: Energy consumption in kWh
            - cups: CUPS identifier
            - metodo: Obtaining method (R=Real, E=Estimated)
    """
    filepath = Path(filepath)
    logger.info(f"Loading consumption data from: {filepath}")

    # Read CSV with Spanish format (semicolon separator, comma decimal)
    df = pd.read_csv(
        filepath,
        sep=';',
        decimal=',',
        encoding='utf-8'
    )

    logger.debug(f"Read {len(df)} records from CSV")

    # Rename columns for consistency
    df.columns = df.columns.str.strip()
    df = df.rename(columns={
        'CUPS': 'cups',
        'Fecha': 'fecha',
        'Hora': 'hora',
        'Consumo_kWh': 'consumption_kwh',
        'Metodo_obtencion': 'metodo'
    })

    # Parse date (DD/MM/YYYY format)
    df['fecha'] = pd.to_datetime(df['fecha'], format='%d/%m/%Y')

    # Convert hour (1-24) to datetime
    # Hour 1 = 00:00-01:00, Hour 24 = 23:00-00:00
    df['hora'] = df['hora'].astype(int) - 1  # Convert to 0-23

    # Create full datetime
    df['datetime'] = df['fecha'] + pd.to_timedelta(df['hora'], unit='h')

    # Set timezone to UTC (assuming data is in UTC or convert if needed)
    df['datetime'] = pd.to_datetime(df['datetime'], utc=True)

    # Set datetime as index
    df = df.set_index('datetime')

    # Drop intermediate columns
    df = df.drop(columns=['fecha', 'hora'])

    # Sort by datetime
    df = df.sort_index()

    # Log statistics
    cups_count = df['cups'].nunique()
    real_records = (df['metodo'] == 'R').sum()
    estimated_records = (df['metodo'] == 'E').sum()

    logger.info(f"Loaded consumption data: {len(df)} records from {df.index.min()} to {df.index.max()}")
    logger.info(f"CUPS identifiers: {cups_count}, Real: {real_records}, Estimated: {estimated_records}")

    return df


def load_generation(filepath: Path | str = "data/raw/generation.json") -> pd.DataFrame:
    """
    Load solar generation data (wrapper for PVGIS format).

    Returns DataFrame with 'generation_kwh' column for consistency.
    """
    df = load_generation_pvgis(filepath)

    # Extract power column and rename for consistency
    # IMPORTANT: P in PVGIS JSON is in W (watts), not kW!
    # Convert W to kW, then kW × 1 hour = kWh energy
    result = pd.DataFrame({
        'generation_kwh': df['P'] / 1000.0,  # Convert W to kW (energy per hour)
        'irradiance_w_m2': df['G(i)'],
        'sun_height_deg': df['H_sun'],
        'temp_celsius': df['T2m'],
        'wind_speed_ms': df['WS10m']
    })

    logger.debug(f"Extracted generation and meteorological variables: {list(result.columns)}")
    return result


def load_consumption(filepath: Path | str = "data/raw/consumption.csv") -> pd.DataFrame:
    """
    Load consumption data (wrapper for Spanish format).

    Returns DataFrame with 'consumption_kwh' column for consistency.
    """
    df = load_consumption_spanish(filepath)
    result = df[['consumption_kwh', 'cups', 'metodo']]
    logger.debug(f"Extracted consumption columns: {list(result.columns)}")
    return result


def create_typical_year(
    df: pd.DataFrame,
    value_col: str,
    method: Literal['first_year', 'last_year', 'mean'] = 'mean'
) -> pd.DataFrame:
    """
    Create a typical year from multi-year data.

    Args:
        df: DataFrame with datetime index and value column
        value_col: Name of the value column to aggregate
        method: Aggregation method:
            - 'first_year': Use first complete year
            - 'last_year': Use last complete year
            - 'mean': Average values by day-of-year and hour

    Returns:
        DataFrame with typical year (365/366 days × 24 hours)
    """
    logger.info(f"Creating typical year using method: {method}")
    df = df.copy()

    original_years = df.index.year.unique()
    logger.debug(f"Original data spans years: {sorted(original_years)}")

    if method == 'first_year':
        first_year = df.index.year.min()
        result = df[df.index.year == first_year]
        logger.info(f"Using first year: {first_year} ({len(result)} records)")
        return result

    elif method == 'last_year':
        last_year = df.index.year.max()
        result = df[df.index.year == last_year]
        logger.info(f"Using last year: {last_year} ({len(result)} records)")
        return result

    elif method == 'mean':
        # Extract temporal features
        df['month'] = df.index.month
        df['day'] = df.index.day
        df['hour'] = df.index.hour

        # Group by month, day, hour and calculate mean
        typical = df.groupby(['month', 'day', 'hour'])[value_col].mean().reset_index()
        logger.debug(f"Averaged {len(df)} records into {len(typical)} typical day-hour combinations")

        # Create datetime for a reference year (2023, non-leap)
        typical['datetime'] = pd.to_datetime(
            '2023-' + typical['month'].astype(str) + '-' +
            typical['day'].astype(str) + ' ' +
            typical['hour'].astype(str) + ':00:00',
            format='%Y-%m-%d %H:%M:%S',
            errors='coerce',
            utc=True
        )

        # Remove invalid dates (like Feb 29 in non-leap years)
        before_drop = len(typical)
        typical = typical.dropna(subset=['datetime'])
        dropped = before_drop - len(typical)
        if dropped > 0:
            logger.debug(f"Dropped {dropped} invalid dates (e.g., Feb 29 in non-leap year)")

        # Set datetime as index and keep only value column
        typical = typical.set_index('datetime')[[value_col]]
        typical = typical.sort_index()

        # Create complete hourly index for the full year (365 days × 24 hours = 8760)
        complete_index = pd.date_range(
            start='2023-01-01 00:00:00',
            end='2023-12-31 23:00:00',
            freq='h',
            tz='UTC'
        )

        records_before_reindex = len(typical)

        # Reindex to ensure ALL hours are present, filling missing with 0
        typical = typical.reindex(complete_index, fill_value=0.0)
        typical.index.name = 'datetime'

        # Rename column back to value_col
        typical.columns = [value_col]

        missing_filled = len(complete_index) - records_before_reindex
        if missing_filled > 0:
            logger.debug(f"Filled {missing_filled} missing hour(s) with 0.0")

        logger.info(f"Created typical year: {len(typical)} records from {typical.index.min()} to {typical.index.max()}")

        return typical

    else:
        raise ValueError(f"Unknown method: {method}. Use 'first_year', 'last_year', or 'mean'")


def load_energy_data(
    generation_path: Path | str = "data/raw/generation.json",
    consumption_path: Path | str = "data/raw/consumption.csv",
    align_method: Literal['inner', 'outer', 'left', 'right'] = 'outer',
    typical_year_method: Optional[Literal['first_year', 'last_year', 'mean']] = None,
    fill_value: float = 0.0
) -> pd.DataFrame:
    """
    Load and merge generation and consumption data.

    Args:
        generation_path: Path to PVGIS generation JSON file
        consumption_path: Path to consumption CSV file
        align_method: How to merge dataframes:
            - 'inner': Only keep timestamps present in both datasets
            - 'outer': Keep all timestamps from both datasets
            - 'left': Keep all generation timestamps
            - 'right': Keep all consumption timestamps
        typical_year_method: If provided, create typical year before merging:
            - 'first_year': Use first complete year from each dataset
            - 'last_year': Use last complete year from each dataset
            - 'mean': Average by day-of-year and hour
        fill_value: Value to use for missing data after merge

    Returns:
        DataFrame with datetime index and columns:
            - generation_kwh: Solar generation (kWh per hour)
            - consumption_kwh: Energy consumption (kWh per hour)
            - irradiance_w_m2: Solar irradiance (W/m²)
            - sun_height_deg: Sun elevation angle (degrees)
            - temp_celsius: Air temperature (°C)
            - wind_speed_ms: Wind speed (m/s)
            - cups: CUPS identifier (from consumption)
            - metodo: Measurement method (from consumption)
            - net_balance_kwh: generation - consumption
            - self_consumption_kwh: min(generation, consumption)
            - surplus_kwh: max(0, generation - consumption)
            - deficit_kwh: max(0, consumption - generation)
    """
    logger.info("=" * 60)
    logger.info("Loading and merging energy data")
    logger.info(f"Align method: {align_method}")
    logger.info(f"Typical year method: {typical_year_method or 'None (use all data)'}")
    logger.info(f"Fill value for missing data: {fill_value}")
    logger.info("=" * 60)

    # Load datasets
    generation = load_generation(generation_path)
    consumption = load_consumption(consumption_path)

    logger.debug(f"Generation shape: {generation.shape}, Consumption shape: {consumption.shape}")

    # Create typical year if requested
    if typical_year_method:
        logger.info(f"Creating typical year for generation dataset...")
        generation = create_typical_year(generation, 'generation_kwh', typical_year_method)
        logger.info(f"Creating typical year for consumption dataset...")
        consumption = create_typical_year(consumption, 'consumption_kwh', typical_year_method)

    # Merge datasets
    logger.info(f"Merging datasets using '{align_method}' method...")
    before_merge_gen = len(generation)
    before_merge_cons = len(consumption)

    df = pd.merge(
        generation,
        consumption,
        left_index=True,
        right_index=True,
        how=align_method,
        suffixes=('_gen', '_cons')
    )

    logger.info(f"Merged result: {len(df)} records from {df.index.min()} to {df.index.max()}")
    logger.debug(f"Records before merge - Generation: {before_merge_gen}, Consumption: {before_merge_cons}")

    # Fill missing values
    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
    nulls_before = df[numeric_cols].isnull().sum().sum()
    df[numeric_cols] = df[numeric_cols].fillna(fill_value)
    logger.debug(f"Filled {nulls_before} missing values with {fill_value}")

    # Calculate balance metrics
    logger.info("Calculating balance metrics...")
    df['net_balance_kwh'] = df['generation_kwh'] - df['consumption_kwh']
    df['self_consumption_kwh'] = df[['generation_kwh', 'consumption_kwh']].min(axis=1)
    df['surplus_kwh'] = (df['generation_kwh'] - df['consumption_kwh']).clip(lower=0)
    df['deficit_kwh'] = (df['consumption_kwh'] - df['generation_kwh']).clip(lower=0)

    # Log summary statistics
    total_gen = df['generation_kwh'].sum()
    total_cons = df['consumption_kwh'].sum()
    total_self_cons = df['self_consumption_kwh'].sum()
    total_surplus = df['surplus_kwh'].sum()
    total_deficit = df['deficit_kwh'].sum()

    logger.info("=" * 60)
    logger.info("Energy Balance Summary:")
    logger.info(f"  Total generation: {total_gen:,.2f} kWh")
    logger.info(f"  Total consumption: {total_cons:,.2f} kWh")
    logger.info(f"  Self-consumption: {total_self_cons:,.2f} kWh ({total_self_cons/total_gen*100:.1f}% of generation)")
    logger.info(f"  Surplus exported: {total_surplus:,.2f} kWh ({total_surplus/total_gen*100:.1f}% of generation)")
    logger.info(f"  Deficit imported: {total_deficit:,.2f} kWh ({total_deficit/total_cons*100:.1f}% of consumption)")
    logger.info("=" * 60)

    return df
