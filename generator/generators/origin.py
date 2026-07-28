"""
origin.py
---------
Generates origin and identification information for a coffee sample.
"""

import random

from generator.constants import (
    COUNTRIES,
    REGIONS,
    FARM_PREFIXES,
    FARM_SUFFIXES,
    PRODUCER_FIRST_NAMES,
    PRODUCER_LAST_NAMES,
    EVALUATION_YEAR,
)

from generator.config import (
    COFFEE_ID_PREFIX,
    BATCH_PREFIX,
    COFFEE_ID_PADDING,
    BATCH_ID_PADDING,
)


# ==========================================================
# ID GENERATORS
# ==========================================================

def generate_coffee_id(index: int) -> str:
    """
    Example:
    CQ00001
    """
    return f"{COFFEE_ID_PREFIX}{index:0{COFFEE_ID_PADDING}d}"


def generate_batch_number(index: int) -> str:
    """
    Example:
    BT0001
    """
    return f"{BATCH_PREFIX}{index:0{BATCH_ID_PADDING}d}"


# ==========================================================
# COUNTRY & REGION
# ==========================================================

def generate_country() -> str:
    """
    Randomly select a coffee-producing country.
    """
    return random.choice(COUNTRIES)


def generate_region(country: str) -> str:
    """
    Select a valid region for the selected country.
    """
    return random.choice(REGIONS[country])


# ==========================================================
# FARM INFORMATION
# ==========================================================

def generate_farm_name() -> str:
    """
    Example:
    Green Estate
    Sunrise Coffee Farm
    Royal Plantation
    """
    prefix = random.choice(FARM_PREFIXES)
    suffix = random.choice(FARM_SUFFIXES)

    return f"{prefix} {suffix}"


# ==========================================================
# PRODUCER
# ==========================================================

def generate_producer() -> str:
    """
    Example:
    Carlos Silva
    Priya Patel
    """
    first = random.choice(PRODUCER_FIRST_NAMES)
    last = random.choice(PRODUCER_LAST_NAMES)

    return f"{first} {last}"


# ==========================================================
# EVALUATION
# ==========================================================

def generate_evaluation_year() -> int:
    return EVALUATION_YEAR


# ==========================================================
# MAIN FUNCTION
# ==========================================================

def generate_origin(index: int) -> dict:
    """
    Generates all origin-related fields for one coffee sample.
    """

    country = generate_country()

    return {
        "Coffee_ID": generate_coffee_id(index),
        "Batch_Number": generate_batch_number(index),
        "Evaluation_Year": generate_evaluation_year(),
        "Country": country,
        "Region": generate_region(country),
        "Farm_Name": generate_farm_name(),
        "Producer": generate_producer(),
    }


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":
    sample = generate_origin(1)

    for key, value in sample.items():
        print(f"{key}: {value}")