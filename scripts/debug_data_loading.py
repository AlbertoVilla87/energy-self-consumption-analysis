#!/usr/bin/env python3
"""Debug script to check data loading and alignment."""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.logging_config import setup_logging
from src.data_loader import load_generation, load_consumption, create_typical_year
import logging

setup_logging(level="INFO")
logger = logging.getLogger(__name__)

# Load raw data
logger.info("=" * 80)
logger.info("1. Loading RAW data")
logger.info("=" * 80)

gen_raw = load_generation('data/raw/generation.json')
logger.info(f"\nGeneration RAW:")
logger.info(f"  Shape: {gen_raw.shape}")
logger.info(f"  Columns: {list(gen_raw.columns)}")
logger.info(f"  Period: {gen_raw.index.min()} to {gen_raw.index.max()}")
logger.info(f"  First timestamps: {list(gen_raw.index[:5])}")
logger.info(f"  Generation sum: {gen_raw['generation_kwh'].sum():.2f} kWh")
logger.info(f"  Generation mean: {gen_raw['generation_kwh'].mean():.4f} kWh")
logger.info(f"  Non-zero generation: {(gen_raw['generation_kwh'] > 0).sum()} records")

cons_raw = load_consumption('data/raw/consumption.csv')
logger.info(f"\nConsumption RAW:")
logger.info(f"  Shape: {cons_raw.shape}")
logger.info(f"  Columns: {list(cons_raw.columns)}")
logger.info(f"  Period: {cons_raw.index.min()} to {cons_raw.index.max()}")
logger.info(f"  First timestamps: {list(cons_raw.index[:5])}")
logger.info(f"  Consumption sum: {cons_raw['consumption_kwh'].sum():.2f} kWh")
logger.info(f"  Consumption mean: {cons_raw['consumption_kwh'].mean():.4f} kWh")
logger.info(f"  Non-zero consumption: {(cons_raw['consumption_kwh'] > 0).sum()} records")

# Create typical years
logger.info("\n" + "=" * 80)
logger.info("2. Creating TYPICAL YEAR")
logger.info("=" * 80)

gen_typical = create_typical_year(gen_raw, 'generation_kwh', 'mean')
logger.info(f"\nGeneration TYPICAL:")
logger.info(f"  Shape: {gen_typical.shape}")
logger.info(f"  Columns: {list(gen_typical.columns)}")
logger.info(f"  Period: {gen_typical.index.min()} to {gen_typical.index.max()}")
logger.info(f"  First timestamps: {list(gen_typical.index[:5])}")
logger.info(f"  Generation sum: {gen_typical['generation_kwh'].sum():.2f} kWh")
logger.info(f"  Generation mean: {gen_typical['generation_kwh'].mean():.4f} kWh")
logger.info(f"  Non-zero generation: {(gen_typical['generation_kwh'] > 0).sum()} records")

cons_typical = create_typical_year(cons_raw, 'consumption_kwh', 'mean')
logger.info(f"\nConsumption TYPICAL:")
logger.info(f"  Shape: {cons_typical.shape}")
logger.info(f"  Columns: {list(cons_typical.columns)}")
logger.info(f"  Period: {cons_typical.index.min()} to {cons_typical.index.max()}")
logger.info(f"  First timestamps: {list(cons_typical.index[:5])}")
logger.info(f"  Consumption sum: {cons_typical['consumption_kwh'].sum():.2f} kWh")
logger.info(f"  Consumption mean: {cons_typical['consumption_kwh'].mean():.4f} kWh")
logger.info(f"  Non-zero consumption: {(cons_typical['consumption_kwh'] > 0).sum()} records")

# Check timestamp alignment
logger.info("\n" + "=" * 80)
logger.info("3. Checking TIMESTAMP ALIGNMENT")
logger.info("=" * 80)

common_timestamps = gen_typical.index.intersection(cons_typical.index)
logger.info(f"\nCommon timestamps: {len(common_timestamps)} out of {len(gen_typical)} (gen) and {len(cons_typical)} (cons)")
logger.info(f"Percentage overlap: {len(common_timestamps)/max(len(gen_typical), len(cons_typical))*100:.1f}%")

if len(common_timestamps) > 0:
    logger.info(f"\nFirst 5 common timestamps:")
    for ts in list(common_timestamps[:5]):
        gen_val = gen_typical.loc[ts, 'generation_kwh']
        cons_val = cons_typical.loc[ts, 'consumption_kwh']
        logger.info(f"  {ts}: Gen={gen_val:.4f} kWh, Cons={cons_val:.4f} kWh")
else:
    logger.error("❌ NO COMMON TIMESTAMPS!")
    logger.info(f"\nGeneration first 5 timestamps:")
    for ts in list(gen_typical.index[:5]):
        logger.info(f"  {ts}")
    logger.info(f"\nConsumption first 5 timestamps:")
    for ts in list(cons_typical.index[:5]):
        logger.info(f"  {ts}")

# Test merge
logger.info("\n" + "=" * 80)
logger.info("4. Testing MERGE")
logger.info("=" * 80)

import pandas as pd
merged = pd.merge(
    gen_typical,
    cons_typical,
    left_index=True,
    right_index=True,
    how='outer',
    suffixes=('_gen', '_cons')
)

logger.info(f"\nMerged shape: {merged.shape}")
logger.info(f"Merged columns: {list(merged.columns)}")

# Fill NaN
merged = merged.fillna(0.0)

# Calculate self-consumption
merged['self_consumption'] = merged[['generation_kwh', 'consumption_kwh']].min(axis=1)

logger.info(f"\nMerged statistics:")
logger.info(f"  Generation sum: {merged['generation_kwh'].sum():.2f} kWh")
logger.info(f"  Consumption sum: {merged['consumption_kwh'].sum():.2f} kWh")
logger.info(f"  Self-consumption sum: {merged['self_consumption'].sum():.2f} kWh")
logger.info(f"  Non-zero generation: {(merged['generation_kwh'] > 0).sum()} records")
logger.info(f"  Non-zero consumption: {(merged['consumption_kwh'] > 0).sum()} records")
logger.info(f"  Non-zero self-consumption: {(merged['self_consumption'] > 0).sum()} records")

if merged['generation_kwh'].sum() > 0:
    rate = merged['self_consumption'].sum() / merged['generation_kwh'].sum() * 100
    logger.info(f"\n✅ Self-consumption rate: {rate:.1f}%")
else:
    logger.error("\n❌ Zero generation!")

logger.info("\nFirst 10 merged records:")
print(merged[['generation_kwh', 'consumption_kwh', 'self_consumption']].head(10))
