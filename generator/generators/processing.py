"""
processing.py
--------------
Generates coffee processing information.

Responsibilities:
- Processing Method
"""

import random

from generator.constants import PROCESSING_METHODS


# ==========================================================
# PROCESSING METHOD
# ==========================================================

def generate_processing_method(country):

    if country == "Indonesia":

        weights = [25, 20, 10, 45]

    elif country == "Brazil":

        weights = [20, 55, 20, 5]

    elif country == "Colombia":

        weights = [60, 20, 15, 5]

    elif country == "Ethiopia":

        weights = [50, 35, 10, 5]

    else:

        weights = [45, 30, 15, 10]

    return random.choices(

        PROCESSING_METHODS,

        weights=weights,

        k=1

    )[0]

# ==========================================================
# MAIN FUNCTION
# ==========================================================

def generate_processing(country):

    return {

        "Processing_Method":
            generate_processing_method(country)

    }

# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    for _ in range(10):
        print(generate_processing())