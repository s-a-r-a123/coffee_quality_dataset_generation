"""
validators.py
--------------
Validation utilities for the Coffee Quality Dataset.
"""

import pandas as pd

from generator.constants import (
    COUNTRIES,
    SPECIES,
    PROCESSING_METHODS,
    ARABICA_VARIETIES,
    ROBUSTA_VARIETIES,
    MIN_SCORE,
    MAX_SCORE,
    QUALITY_GRADES,
)

REQUIRED_COLUMNS = [

    "Coffee_ID",
    "Batch_Number",
    "Evaluation_Year",

    "Country",
    "Region",
    "Farm_Name",
    "Producer",

    "Species",
    "Variety",
    "Harvest_Year",

    "Processing_Method",

    "Altitude_m",
    "Moisture_Percentage",
    "Bean_Size_mm",
    "Bean_Density_gcm3",

    "Aroma",
    "Flavor",
    "Aftertaste",
    "Acidity",
    "Body",
    "Balance",
    "Uniformity",
    "Clean_Cup",
    "Sweetness",
    "Overall",

    "Category_One_Defects",
    "Category_Two_Defects",

    "Total_Cup_Points",
    "Quality_Grade"

]


# ==========================================================
# BASIC CHECKS
# ==========================================================

def validate_columns(df):

    missing = [
        col
        for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing:
        raise ValueError(f"Missing columns: {missing}")


def validate_unique_ids(df):

    if df["Coffee_ID"].duplicated().any():
        raise ValueError("Duplicate Coffee_ID detected.")


def validate_missing_values(df):

    missing = df.isnull().sum().sum()

    if missing > 0:
        raise ValueError(f"Dataset contains {missing} missing values.")


# ==========================================================
# CATEGORY VALIDATION
# ==========================================================

def validate_country(df):

    invalid = df[
        ~df["Country"].isin(COUNTRIES)
    ]

    if len(invalid):
        raise ValueError("Invalid country detected.")


def validate_species(df):

    invalid = df[
        ~df["Species"].isin(SPECIES)
    ]

    if len(invalid):
        raise ValueError("Invalid species detected.")


def validate_varieties(df):

    arabica = df[df["Species"] == "Arabica"]

    robusta = df[df["Species"] == "Robusta"]

    if not arabica["Variety"].isin(
        ARABICA_VARIETIES
    ).all():

        raise ValueError(
            "Invalid Arabica variety detected."
        )

    if not robusta["Variety"].isin(
        ROBUSTA_VARIETIES
    ).all():

        raise ValueError(
            "Invalid Robusta variety detected."
        )


def validate_processing(df):

    invalid = df[
        ~df["Processing_Method"].isin(
            PROCESSING_METHODS
        )
    ]

    if len(invalid):
        raise ValueError(
            "Invalid processing method."
        )


# ==========================================================
# SCORE VALIDATION
# ==========================================================

def validate_scores(df):

    score_columns = [

        "Aroma",
        "Flavor",
        "Aftertaste",
        "Acidity",
        "Body",
        "Balance",
        "Uniformity",
        "Clean_Cup",
        "Sweetness",
        "Overall"

    ]

    for column in score_columns:

        invalid = df[
            (df[column] < MIN_SCORE)
            |
            (df[column] > MAX_SCORE)
        ]

        if len(invalid):

            raise ValueError(
                f"{column} contains invalid values."
            )


# ==========================================================
# TOTAL SCORE
# ==========================================================

def validate_total_score(df):

    invalid = df[
        (df["Total_Cup_Points"] < 60)
        |
        (df["Total_Cup_Points"] > 100)
    ]

    if len(invalid):

        raise ValueError(
            "Invalid Total Cup Points."
        )


# ==========================================================
# QUALITY GRADE
# ==========================================================

VALID_GRADES = list(
    QUALITY_GRADES.values()
)


def validate_quality_grade(df):

    invalid = df[
        ~df["Quality_Grade"].isin(
            VALID_GRADES
        )
    ]

    if len(invalid):

        raise ValueError(
            "Invalid Quality Grade."
        )


# ==========================================================
# PHYSICAL ATTRIBUTES
# ==========================================================

def validate_physical(df):

    if (df["Altitude_m"] <= 0).any():
        raise ValueError("Invalid altitude.")

    if (df["Moisture_Percentage"] <= 0).any():
        raise ValueError("Invalid moisture.")

    if (df["Bean_Size_mm"] <= 0).any():
        raise ValueError("Invalid bean size.")

    if (df["Bean_Density_gcm3"] <= 0).any():
        raise ValueError("Invalid bean density.")


# ==========================================================
# DEFECTS
# ==========================================================

def validate_defects(df):

    if (df["Category_One_Defects"] < 0).any():
        raise ValueError(
            "Negative Category One defects."
        )

    if (df["Category_Two_Defects"] < 0).any():
        raise ValueError(
            "Negative Category Two defects."
        )


# ==========================================================
# COMPLETE VALIDATION
# ==========================================================

def validate_dataset(df):

    print("=" * 60)
    print("Running dataset validation...")
    print("=" * 60)

    validate_columns(df)

    validate_unique_ids(df)

    validate_missing_values(df)

    validate_country(df)

    validate_species(df)

    validate_varieties(df)

    validate_processing(df)

    validate_scores(df)

    validate_total_score(df)

    validate_quality_grade(df)

    validate_physical(df)

    validate_defects(df)

    print("Validation Successful!")
    print("=" * 60)

    return True


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    print(
        "validators.py loaded successfully."
    )