"""
rule_engine.py
--------------
Applies realistic business rules to generated coffee samples.

This module DOES NOT generate new data.

It only adjusts existing values.
"""

from copy import deepcopy


# ==========================================================
# HELPER
# ==========================================================

def clamp(value, minimum=6.0, maximum=10.0):
    """
    Prevent sensory scores from exceeding limits.
    """
    return round(max(minimum, min(value, maximum)), 2)


# ==========================================================
# ALTITUDE RULE
# ==========================================================

def apply_altitude_rules(sample):

    altitude = sample["Altitude_m"]

    if altitude >= 2000:

        sample["Aroma"] += 0.20
        sample["Acidity"] += 0.20
        sample["Flavor"] += 0.10

    elif altitude >= 1700:

        sample["Aroma"] += 0.10
        sample["Acidity"] += 0.10


# ==========================================================
# COUNTRY RULES
# ==========================================================

def apply_country_rules(sample):

    country = sample["Country"]

    if country == "Ethiopia":
        sample["Aroma"] += 0.20
        sample["Sweetness"] += 0.10

    elif country == "Kenya":
        sample["Acidity"] += 0.20

    elif country == "Brazil":
        sample["Body"] += 0.20

    elif country == "Colombia":
        sample["Balance"] += 0.20

    elif country == "Panama":
        sample["Overall"] += 0.20


# ==========================================================
# PROCESSING RULES
# ==========================================================

def apply_processing_rules(sample):

    processing = sample["Processing_Method"]

    if processing == "Natural":

        sample["Sweetness"] += 0.20
        sample["Body"] += 0.10

    elif processing == "Washed":

        sample["Clean_Cup"] += 0.20
        sample["Acidity"] += 0.10

    elif processing == "Honey":

        sample["Sweetness"] += 0.15
        sample["Balance"] += 0.10

    elif processing == "Wet Hulled":

        sample["Body"] += 0.20


# ==========================================================
# SPECIES RULE
# ==========================================================

def apply_species_rules(sample):

    if sample["Species"] == "Arabica":

        sample["Overall"] += 0.10
        sample["Flavor"] += 0.10

    else:

        sample["Body"] += 0.10


# ==========================================================
# HARVEST YEAR RULE
# ==========================================================

def apply_harvest_year_rules(sample):

    age = sample["Evaluation_Year"] - sample["Harvest_Year"]

    if age >= 4:

        sample["Aroma"] -= 0.20
        sample["Flavor"] -= 0.20

    elif age >= 2:

        sample["Aroma"] -= 0.10


# ==========================================================
# DEFECT RULES
# ==========================================================

def apply_defect_rules(sample):

    c1 = sample["Category_One_Defects"]
    c2 = sample["Category_Two_Defects"]

    penalty = (c1 * 0.40) + (c2 * 0.03)

    sample["Overall"] -= penalty
    sample["Flavor"] -= penalty / 2
    sample["Clean_Cup"] -= penalty / 2

# ==========================================================
# QUALITY GRADE
# ==========================================================

def assign_quality_grade(score):

    if score >= 90:
        return "Outstanding"

    elif score >= 85:
        return "Excellent"

    elif score >= 80:
        return "Very Good"

    elif score >= 75:
        return "Good"

    elif score >= 70:
        return "Average"

    return "Below Average"

# ==========================================================
# NORMALIZE SCORES
# ==========================================================

def normalize_scores(sample):

    sensory_columns = [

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

    for column in sensory_columns:

        sample[column] = clamp(sample[column])


# ==========================================================
# RECALCULATE TOTAL SCORE
# ==========================================================

def recalculate_total_score(sample):

    sensory_columns = [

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

    average = sum(sample[col] for col in sensory_columns) / len(sensory_columns)

    total = round(average * 10, 2)

    sample["Total_Cup_Points"] = total

    sample["Quality_Grade"] = assign_quality_grade(total)

# ==========================================================
# MAIN FUNCTION
# ==========================================================

def apply_rules(sample):

    sample = deepcopy(sample)

    apply_altitude_rules(sample)

    apply_country_rules(sample)

    apply_processing_rules(sample)

    apply_species_rules(sample)

    apply_harvest_year_rules(sample)

    apply_defect_rules(sample)

    normalize_scores(sample)

    recalculate_total_score(sample)

    return sample


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    sample = {

        "Country": "Ethiopia",

        "Altitude_m": 2150,

        "Species": "Arabica",

        "Processing_Method": "Washed",

        "Harvest_Year": 2023,

        "Evaluation_Year": 2026,

        "Category_One_Defects": 0,

        "Category_Two_Defects": 2,

        "Aroma": 8.2,

        "Flavor": 8.3,

        "Aftertaste": 8.1,

        "Acidity": 8.4,

        "Body": 8.0,

        "Balance": 8.2,

        "Uniformity": 9.5,

        "Clean_Cup": 9.4,

        "Sweetness": 8.7,

        "Overall": 8.2

    }

    updated = apply_rules(sample)

    print("\nBefore\n")

    for k, v in sample.items():
        print(f"{k:25}: {v}")

    print("\nAfter\n")

    for k, v in updated.items():
        print(f"{k:25}: {v}")