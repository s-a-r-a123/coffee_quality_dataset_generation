"""
defects.py
-----------
Generates coffee defect information.

Responsibilities:
- Category One Defects
- Category Two Defects
"""

import random

from generator.constants import (
    CATEGORY_ONE_DEFECT_RANGE,
    CATEGORY_TWO_DEFECT_RANGE,
)


# ==========================================================
# CATEGORY ONE DEFECTS
# ==========================================================

def generate_category_one_defects() -> int:
    """
    Category One defects are very rare in specialty coffee.

    Probability Distribution

    0 defects -> 90%
    1 defect  -> 8%
    2 defects -> 2%
    """

    return random.choices(
        population=[0, 1, 2],
        weights=[90, 8, 2],
        k=1
    )[0]


# ==========================================================
# CATEGORY TWO DEFECTS
# ==========================================================

def generate_category_two_defects() -> int:
    """
    Category Two defects are usually low.

    Values closer to zero are much more common.
    """

    values = list(
        range(
            CATEGORY_TWO_DEFECT_RANGE[0],
            CATEGORY_TWO_DEFECT_RANGE[1] + 1
        )
    )

    weights = [
        18,
        17,
        16,
        15,
        14,
        13,
        12,
        11,
        10,
        9,
        8,
        7,
        6,
        5,
        4,
        3,
        2,
        2,
        1,
        1,
        1
    ]

    return random.choices(
        values,
        weights=weights,
        k=1
    )[0]


# ==========================================================
# QUALITY FLAG
# ==========================================================

def determine_quality_flag(category_one: int,
                           category_two: int) -> str:
    """
    Simple quality classification based on defects.
    """

    if category_one == 0 and category_two <= 3:
        return "Excellent"

    if category_one == 0 and category_two <= 7:
        return "Very Good"

    if category_one <= 1 and category_two <= 12:
        return "Good"

    return "Needs Improvement"


# ==========================================================
# MAIN FUNCTION
# ==========================================================

def generate_defects() -> dict:
    """
    Generate defect information.
    """

    category_one = generate_category_one_defects()

    category_two = generate_category_two_defects()

    return {

        "Category_One_Defects": category_one,

        "Category_Two_Defects": category_two

    }


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    for _ in range(10):

        print(generate_defects())