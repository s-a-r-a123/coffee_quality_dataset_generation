"""
coffee.py
----------
Generates coffee-specific information.

Responsibilities:
- Species
- Variety
- Harvest Year
"""

import random

from generator.constants import (
    SPECIES,
    ARABICA_VARIETIES,
    ROBUSTA_VARIETIES,
    HARVEST_YEAR_RANGE,
)


# ==========================================================
# SPECIES
# ==========================================================

def generate_species() -> str:
    """
    Generate coffee species.

    Arabica is more common than Robusta in specialty coffee,
    so we use weighted probabilities.
    """

    return random.choices(
        population=SPECIES,
        weights=[85, 15],
        k=1
    )[0]


# ==========================================================
# VARIETY
# ==========================================================

def generate_variety(species: str) -> str:
    """
    Generate a coffee variety based on the species.
    """

    if species == "Arabica":
        return random.choice(ARABICA_VARIETIES)

    return random.choice(ROBUSTA_VARIETIES)


# ==========================================================
# HARVEST YEAR
# ==========================================================

def generate_harvest_year() -> int:
    """
    Generate the harvest year.
    """

    return random.randint(
        HARVEST_YEAR_RANGE[0],
        HARVEST_YEAR_RANGE[1]
    )


# ==========================================================
# MAIN FUNCTION
# ==========================================================

def generate_coffee_characteristics() -> dict:
    """
    Generate all coffee-related information.
    """

    species = generate_species()

    return {
        "Species": species,
        "Variety": generate_variety(species),
        "Harvest_Year": generate_harvest_year(),
    }


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    for i in range(5):

        sample = generate_coffee_characteristics()

        print(sample)