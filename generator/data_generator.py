"""
data_generator.py
-----------------

Main orchestration module.

Responsibilities
----------------
1. Generate coffee samples
2. Apply business rules
3. Validate dataset
4. Export CSV
"""

import random

import pandas as pd

from generator.config import (
    NUMBER_OF_ROWS,
    RANDOM_SEED,
    OUTPUT_FILE,
    EXPORT_INDEX,
    CSV_ENCODING,
)

from generator.generators.origin import generate_origin

from generator.generators.coffee import (
    generate_coffee_characteristics,
)

from generator.generators.processing import (
    generate_processing,
)

from generator.generators.physical import (
    generate_physical_attributes,
)

from generator.generators.sensory import (
    generate_sensory_attributes,
)

from generator.generators.defects import (
    generate_defects,
)

from generator.rule_engine import apply_rules

from generator.validators import validate_dataset


# ==========================================================
# RANDOM SEED
# ==========================================================

random.seed(RANDOM_SEED)


# ==========================================================
# GENERATE ONE RECORD
# ==========================================================

def generate_record(index: int):

    record = {}

    # ---------------------------------------------
    # Origin
    # ---------------------------------------------

    origin = generate_origin(index)

    record.update(origin)

    # ---------------------------------------------
    # Coffee
    # ---------------------------------------------

    coffee = generate_coffee_characteristics()

    record.update(coffee)

    # ---------------------------------------------
    # Processing
    # ---------------------------------------------

    processing = generate_processing(
        record["Country"]
    )

    record.update(processing)

    # ---------------------------------------------
    # Physical
    # ---------------------------------------------

    physical = generate_physical_attributes(
        record["Country"]
    )

    record.update(physical)

    # ---------------------------------------------
    # Sensory
    # ---------------------------------------------

    sensory = generate_sensory_attributes()

    record.update(sensory)

    # ---------------------------------------------
    # Defects
    # ---------------------------------------------

    defects = generate_defects()

    record.update(defects)

    # ---------------------------------------------
    # Apply Rules
    # ---------------------------------------------

    record = apply_rules(record)

    return record


# ==========================================================
# GENERATE DATASET
# ==========================================================

def generate_dataset():

    rows = []

    print("=" * 60)
    print("Generating Coffee Dataset")
    print("=" * 60)

    for i in range(1, NUMBER_OF_ROWS + 1):

        rows.append(
            generate_record(i)
        )

        if i % 500 == 0:

            print(
                f"Generated {i}/{NUMBER_OF_ROWS} records..."
            )

    df = pd.DataFrame(rows)

    return df


# ==========================================================
# EXPORT
# ==========================================================

def export_dataset(df):

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_csv(

        OUTPUT_FILE,

        index=EXPORT_INDEX,

        encoding=CSV_ENCODING

    )

    print()
    print("=" * 60)
    print("Dataset exported successfully!")
    print(f"Location : {OUTPUT_FILE}")
    print("=" * 60)


# ==========================================================
# SUMMARY
# ==========================================================

def print_summary(df):

    print()
    print("=" * 60)
    print("DATASET SUMMARY")
    print("=" * 60)

    print()

    print(f"Rows    : {len(df)}")

    print(f"Columns : {len(df.columns)}")

    print()

    print(
        f"Average Cup Score : "
        f"{df['Total_Cup_Points'].mean():.2f}"
    )

    print()

    print("Country Distribution")

    print(
        df["Country"]
        .value_counts()
    )

    print()

    print("Processing Distribution")

    print(
        df["Processing_Method"]
        .value_counts()
    )

    print()

    print("Quality Grades")

    print(
        df["Quality_Grade"]
        .value_counts()
    )


# ==========================================================
# MAIN
# ==========================================================

def main():

    dataset = generate_dataset()

    validate_dataset(dataset)

    export_dataset(dataset)

    print_summary(dataset)


if __name__ == "__main__":

    main()