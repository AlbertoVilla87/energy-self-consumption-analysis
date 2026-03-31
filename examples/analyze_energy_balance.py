#!/usr/bin/env python3
"""
Example script: Analyze energy balance from generation and consumption data.

This script demonstrates:
- Proper logging configuration
- Loading and merging datasets
- Creating typical year
- Calculating energy metrics
- Aggregating by month/hour
"""

import logging
from pathlib import Path
import sys

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.logging_config import setup_logging
from src.data_loader import load_energy_data


def main():
    """Main analysis function."""
    # Configure logging
    setup_logging(
        level="INFO",
        log_file="logs/energy_analysis.log"
    )
    logger = logging.getLogger(__name__)

    logger.info("=" * 80)
    logger.info("Energy Balance Analysis")
    logger.info("=" * 80)

    # Load and merge data with typical year
    logger.info("\n[1] Loading and merging datasets...")
    df = load_energy_data(
        generation_path="data/raw/generation.json",
        consumption_path="data/raw/consumption.csv",
        align_method='outer',
        typical_year_method='mean',  # Create typical year by averaging
        fill_value=0.0
    )
    # Note: load_energy_data already logs detailed information about the process

    # Monthly aggregation
    logger.info("\n[2] Calculating monthly aggregates...")
    monthly = df.resample('M').agg({
        'generation_kwh': 'sum',
        'consumption_kwh': 'sum',
        'self_consumption_kwh': 'sum',
        'surplus_kwh': 'sum',
        'deficit_kwh': 'sum'
    })

    # Calculate monthly rates
    monthly['self_consumption_rate'] = (
        monthly['self_consumption_kwh'] / monthly['generation_kwh'] * 100
    )
    monthly['self_sufficiency_rate'] = (
        monthly['self_consumption_kwh'] / monthly['consumption_kwh'] * 100
    )

    logger.info("Monthly Summary:")
    for month, row in monthly.iterrows():
        logger.info(
            f"  {month.strftime('%B')}: "
            f"Gen={row['generation_kwh']:.0f} kWh, "
            f"Cons={row['consumption_kwh']:.0f} kWh, "
            f"Self-cons rate={row['self_consumption_rate']:.1f}%"
        )

    # Hourly profile (average by hour of day)
    logger.info("\n[3] Calculating hourly profile...")
    df['hour'] = df.index.hour
    hourly_profile = df.groupby('hour').agg({
        'generation_kwh': 'mean',
        'consumption_kwh': 'mean',
        'self_consumption_kwh': 'mean',
        'surplus_kwh': 'mean',
        'deficit_kwh': 'mean'
    })

    logger.info("Hourly Profile (peak hours):")
    peak_gen_hour = hourly_profile['generation_kwh'].idxmax()
    peak_cons_hour = hourly_profile['consumption_kwh'].idxmax()
    logger.info(f"  Peak generation: {peak_gen_hour}:00 ({hourly_profile.loc[peak_gen_hour, 'generation_kwh']:.2f} kWh avg)")
    logger.info(f"  Peak consumption: {peak_cons_hour}:00 ({hourly_profile.loc[peak_cons_hour, 'consumption_kwh']:.2f} kWh avg)")

    # Best and worst self-consumption hours
    hourly_profile['match_efficiency'] = (
        hourly_profile['self_consumption_kwh'] /
        hourly_profile[['generation_kwh', 'consumption_kwh']].max(axis=1) * 100
    )
    best_hour = hourly_profile['match_efficiency'].idxmax()
    worst_hour = hourly_profile[hourly_profile['generation_kwh'] > 0]['match_efficiency'].idxmin()

    logger.info(f"  Best match hour: {best_hour}:00 ({hourly_profile.loc[best_hour, 'match_efficiency']:.1f}% efficiency)")
    logger.info(f"  Worst match hour: {worst_hour}:00 ({hourly_profile.loc[worst_hour, 'match_efficiency']:.1f}% efficiency)")

    # Annual metrics (already logged by load_energy_data, but we can calculate more)
    logger.info("\n[4] Additional annual metrics...")

    total_gen = df['generation_kwh'].sum()
    total_cons = df['consumption_kwh'].sum()
    total_self_cons = df['self_consumption_kwh'].sum()

    # Assuming 7 kWp installation
    peak_power_kwp = 7.0
    hours_per_year = len(df)
    theoretical_max = peak_power_kwp * hours_per_year
    capacity_factor = (total_gen / theoretical_max) * 100
    specific_production = total_gen / peak_power_kwp

    logger.info("System Performance:")
    logger.info(f"  Installed capacity: {peak_power_kwp} kWp")
    logger.info(f"  Capacity factor: {capacity_factor:.1f}%")
    logger.info(f"  Specific production: {specific_production:.0f} kWh/kWp/year")
    logger.info(f"  Peak sun hours equivalent: {specific_production:.0f} h/year")

    # Coverage analysis
    logger.info("\nCoverage Analysis:")
    hours_full_coverage = (df['generation_kwh'] >= df['consumption_kwh']).sum()
    hours_partial_coverage = ((df['generation_kwh'] > 0) & (df['generation_kwh'] < df['consumption_kwh'])).sum()
    hours_no_coverage = (df['generation_kwh'] == 0).sum()

    logger.info(f"  Full coverage (Gen ≥ Cons): {hours_full_coverage} hours ({hours_full_coverage/len(df)*100:.1f}%)")
    logger.info(f"  Partial coverage (0 < Gen < Cons): {hours_partial_coverage} hours ({hours_partial_coverage/len(df)*100:.1f}%)")
    logger.info(f"  No coverage (Gen = 0): {hours_no_coverage} hours ({hours_no_coverage/len(df)*100:.1f}%)")

    logger.info("\n" + "=" * 80)
    logger.info("Analysis complete!")
    logger.info("=" * 80)


if __name__ == "__main__":
    main()
