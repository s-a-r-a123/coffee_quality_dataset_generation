"""
constants.py
-------------
Stores all constant values used throughout the project.
No functions should be defined here.
"""

# ==========================================================
# COUNTRIES
# ==========================================================

COUNTRIES = [
    "Brazil",
    "Colombia",
    "Ethiopia",
    "Kenya",
    "Guatemala",
    "Costa Rica",
    "Panama",
    "India",
    "Indonesia",
    "Honduras"
]

# ==========================================================
# REGIONS
# ==========================================================

REGIONS = {
    "Brazil": [
        "Minas Gerais",
        "Sao Paulo",
        "Bahia",
        "Parana"
    ],

    "Colombia": [
        "Huila",
        "Antioquia",
        "Narino",
        "Tolima"
    ],

    "Ethiopia": [
        "Sidama",
        "Yirgacheffe",
        "Limu",
        "Guji"
    ],

    "Kenya": [
        "Nyeri",
        "Kirinyaga",
        "Kiambu",
        "Muranga"
    ],

    "Guatemala": [
        "Huehuetenango",
        "Antigua",
        "Atitlan",
        "Coban"
    ],

    "Costa Rica": [
        "Tarrazu",
        "West Valley",
        "Central Valley",
        "Brunca"
    ],

    "Panama": [
        "Boquete",
        "Volcan",
        "Renacimiento",
        "Santa Clara"
    ],

    "India": [
        "Coorg",
        "Chikmagalur",
        "Wayanad",
        "Araku Valley"
    ],

    "Indonesia": [
        "Sumatra",
        "Java",
        "Sulawesi",
        "Bali"
    ],

    "Honduras": [
        "Copan",
        "Comayagua",
        "La Paz",
        "Ocotepeque"
    ]
}

# ==========================================================
# COFFEE SPECIES
# ==========================================================

SPECIES = [
    "Arabica",
    "Robusta"
]

# ==========================================================
# ARABICA VARIETIES
# ==========================================================

ARABICA_VARIETIES = [
    "Bourbon",
    "Typica",
    "Caturra",
    "Catuai",
    "SL28",
    "SL34",
    "Gesha",
    "Pacamara"
]

# ==========================================================
# ROBUSTA VARIETIES
# ==========================================================

ROBUSTA_VARIETIES = [
    "Nganda",
    "Erecta",
    "Conilon"
]

# ==========================================================
# PROCESSING METHODS
# ==========================================================

PROCESSING_METHODS = [
    "Washed",
    "Natural",
    "Honey",
    "Wet Hulled"
]

# ==========================================================
# FARM NAME PARTS
# ==========================================================

FARM_PREFIXES = [
    "Green",
    "Blue",
    "Golden",
    "Mountain",
    "Royal",
    "Highland",
    "Sunrise",
    "Silver",
    "Valley",
    "River"
]

FARM_SUFFIXES = [
    "Estate",
    "Farm",
    "Plantation",
    "Coffee Estate",
    "Coffee Farm"
]

# ==========================================================
# PRODUCER FIRST NAMES
# ==========================================================

PRODUCER_FIRST_NAMES = [
    "Carlos",
    "Maria",
    "Jose",
    "Daniel",
    "Anna",
    "John",
    "David",
    "Samuel",
    "Grace",
    "Emily",
    "Arjun",
    "Rahul",
    "Asha",
    "Priya"
]

# ==========================================================
# PRODUCER LAST NAMES
# ==========================================================

PRODUCER_LAST_NAMES = [
    "Silva",
    "Lopez",
    "Fernandez",
    "Patel",
    "Smith",
    "Brown",
    "Kimani",
    "Bekele",
    "Perera",
    "Johnson"
]

# ==========================================================
# ALTITUDE RANGES (meters)
# ==========================================================

ALTITUDE_RANGES = {

    "Brazil": (700, 1400),

    "Colombia": (1200, 2200),

    "Ethiopia": (1500, 2400),

    "Kenya": (1400, 2200),

    "Guatemala": (1200, 2200),

    "Costa Rica": (1000, 1900),

    "Panama": (1300, 2200),

    "India": (900, 1800),

    "Indonesia": (800, 1700),

    "Honduras": (900, 1900)
}

# ==========================================================
# SCORE LIMITS
# ==========================================================

MIN_SCORE = 6.00
MAX_SCORE = 10.00

# ==========================================================
# PHYSICAL ATTRIBUTE LIMITS
# ==========================================================

MOISTURE_RANGE = (9.5, 13.0)

BEAN_SIZE_RANGE = (14.0, 20.0)

DENSITY_RANGE = (0.60, 0.85)

# ==========================================================
# DEFECT LIMITS
# ==========================================================

CATEGORY_ONE_DEFECT_RANGE = (0, 5)

CATEGORY_TWO_DEFECT_RANGE = (0, 20)

# ==========================================================
# YEARS
# ==========================================================

HARVEST_YEAR_RANGE = (2020, 2026)

EVALUATION_YEAR = 2026

# ==========================================================
# QUALITY GRADES
# ==========================================================

QUALITY_GRADES = {
    90: "Outstanding",
    85: "Excellent",
    80: "Very Good",
    75: "Good",
    70: "Average",
    0: "Below Average"
}