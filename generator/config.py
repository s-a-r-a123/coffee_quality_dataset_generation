"""
config.py
----------
Central configuration for the Coffee Quality Dataset Generator.

Only project settings should be stored here.
No business logic or data generation functions.
"""

from pathlib import Path

# ==========================================================
# PROJECT PATHS
# ==========================================================

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Data folder
DATA_DIR = PROJECT_ROOT / "data"

# Output CSV file
OUTPUT_FILE = DATA_DIR / "coffee_quality_dataset.csv"

# ==========================================================
# DATASET SETTINGS
# ==========================================================

# Number of coffee samples to generate
NUMBER_OF_ROWS = 6700

# Random seed for reproducibility
RANDOM_SEED = 42

# ==========================================================
# DATA FORMATTING
# ==========================================================

# Decimal places for floating-point values
ROUND_DECIMALS = 2

# CSV Encoding
CSV_ENCODING = "utf-8"

# Include DataFrame index while exporting
EXPORT_INDEX = False

# ==========================================================
# IDENTIFIER SETTINGS
# ==========================================================

COFFEE_ID_PREFIX = "CQ"

BATCH_PREFIX = "BT"

COFFEE_ID_PADDING = 5

BATCH_ID_PADDING = 4

# Example:
# Coffee ID -> CQ00001
# Batch ID  -> BT0001

# ==========================================================
# DATA VALIDATION
# ==========================================================

ENABLE_VALIDATION = True

STOP_ON_VALIDATION_ERROR = True

# ==========================================================
# SCORE SETTINGS
# ==========================================================

SCORE_DECIMALS = 2

# ==========================================================
# PHYSICAL ATTRIBUTE SETTINGS
# ==========================================================

ALTITUDE_DECIMALS = 0

MOISTURE_DECIMALS = 2

DENSITY_DECIMALS = 3

BEAN_SIZE_DECIMALS = 1

# ==========================================================
# DATA GENERATION SETTINGS
# ==========================================================

GENERATE_DUPLICATES = False

GENERATE_MISSING_VALUES = False

# ==========================================================
# LOGGING
# ==========================================================

SHOW_PROGRESS = True

PRINT_SUMMARY = True

# ==========================================================
# EXPORT SETTINGS
# ==========================================================

OVERWRITE_EXISTING_FILE = True

AUTO_CREATE_DATA_DIRECTORY = True