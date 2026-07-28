"""
sensory.py
-----------
Generates sensory evaluation scores for a coffee sample.

Responsibilities:
- Aroma
- Flavor
- Aftertaste
- Acidity
- Body
- Balance
- Uniformity
- Clean Cup
- Sweetness
- Overall
- Total Cup Points
"""

import random

from generator.constants import (
    MIN_SCORE,
    MAX_SCORE,
)

from generator.config import SCORE_DECIMALS


# ==========================================================
# HELPER FUNCTION
# ==========================================================

def generate_score() -> float:
    """
    Generate a realistic specialty coffee score.
    """

    score = random.uniform(7.0, 9.5)

    return round(score, SCORE_DECIMALS)


# ==========================================================
# INDIVIDUAL ATTRIBUTES
# ==========================================================

def generate_aroma():
    return generate_score()


def generate_flavor():
    return generate_score()


def generate_aftertaste():
    return generate_score()


def generate_acidity():
    return generate_score()


def generate_body():
    return generate_score()


def generate_balance():
    return generate_score()


def generate_uniformity():
    return round(random.uniform(8.5, MAX_SCORE), SCORE_DECIMALS)


def generate_clean_cup():
    return round(random.uniform(8.5, MAX_SCORE), SCORE_DECIMALS)


def generate_sweetness():
    return round(random.uniform(8.0, MAX_SCORE), SCORE_DECIMALS)


def generate_overall():
    return generate_score()


# ==========================================================
# TOTAL CUP POINTS
# ==========================================================

def calculate_total_score(scores: dict) -> float:
    """
    Calculate Total Cup Points as the average of all
    sensory attributes multiplied by 10.

    Final range:
    approximately 70–95
    """

    average = sum(scores.values()) / len(scores)

    return round(average * 10, 2)


# ==========================================================
# MAIN FUNCTION
# ==========================================================

def generate_sensory_attributes() -> dict:

    scores = {

        "Aroma": generate_aroma(),

        "Flavor": generate_flavor(),

        "Aftertaste": generate_aftertaste(),

        "Acidity": generate_acidity(),

        "Body": generate_body(),

        "Balance": generate_balance(),

        "Uniformity": generate_uniformity(),

        "Clean_Cup": generate_clean_cup(),

        "Sweetness": generate_sweetness(),

        "Overall": generate_overall(),

    }

    scores["Total_Cup_Points"] = calculate_total_score(scores)

    return scores


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    sample = generate_sensory_attributes()

    for key, value in sample.items():
        print(f"{key:20} : {value}")