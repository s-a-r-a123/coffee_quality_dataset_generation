"""
physical.py
------------
Generates physical characteristics of a coffee sample.

Responsibilities:
- Altitude
- Moisture Percentage
- Bean Size
- Bean Density
"""

import random

from generator.constants import (
    ALTITUDE_RANGES,
    MOISTURE_RANGE,
    BEAN_SIZE_RANGE,
    DENSITY_RANGE,
)

from generator.config import (
    ALTITUDE_DECIMALS,
    MOISTURE_DECIMALS,
    BEAN_SIZE_DECIMALS,
    DENSITY_DECIMALS,
)


# ==========================================================
# ALTITUDE
# ==========================================================

def generate_altitude(country: str) -> float:
    """
    Generate altitude based on the selected country.
    """

    minimum, maximum = ALTITUDE_RANGES[country]

    altitude = random.uniform(minimum, maximum)

    return round(altitude, ALTITUDE_DECIMALS)


# ==========================================================
# MOISTURE
# ==========================================================

def generate_moisture() -> float:
    """
    Generate bean moisture percentage.
    """

    moisture = random.uniform(
        MOISTURE_RANGE[0],
        MOISTURE_RANGE[1]
    )

    return round(moisture, MOISTURE_DECIMALS)


# ==========================================================
# BEAN SIZE
# ==========================================================

def generate_bean_size() -> float:
    """
    Generate bean size in millimeters.
    """

    bean_size = random.uniform(
        BEAN_SIZE_RANGE[0],
        BEAN_SIZE_RANGE[1]
    )

    return round(bean_size, BEAN_SIZE_DECIMALS)


# ==========================================================
# BEAN DENSITY
# ==========================================================

def generate_density() -> float:
    """
    Generate bean density (g/cm³).
    """

    density = random.uniform(
        DENSITY_RANGE[0],
        DENSITY_RANGE[1]
    )

    return round(density, DENSITY_DECIMALS)


# ==========================================================
# MAIN FUNCTION
# ==========================================================

def generate_physical_attributes(country: str) -> dict:
    """
    Generate all physical attributes.

    Requires the selected country because
    altitude depends on the origin.
    """

    return {
        "Altitude_m": generate_altitude(country),
        "Moisture_Percentage": generate_moisture(),
        "Bean_Size_mm": generate_bean_size(),
        "Bean_Density_gcm3": generate_density(),
    }


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    sample = generate_physical_attributes("Ethiopia")

    for key, value in sample.items():
        print(f"{key}: {value}")