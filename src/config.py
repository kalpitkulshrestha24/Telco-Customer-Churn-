import os

# Base project directory (assumes main.py is at project root)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(BASE_DIR)

DATA_DIR = os.path.join(PROJECT_ROOT, "data")

RAW_DIR = os.path.join(DATA_DIR, "raw")
BRONZE_DIR = os.path.join(DATA_DIR, "bronze")
SILVER_DIR = os.path.join(DATA_DIR, "silver")
GOLD_DIR = os.path.join(DATA_DIR, "gold")

# File / table names
RAW_TELCO_PATH = os.path.join(RAW_DIR, "telco_churn.csv")
BRONZE_TELCO_PATH = os.path.join(BRONZE_DIR, "telco_churn")
SILVER_TELCO_PATH = os.path.join(SILVER_DIR, "telco_churn_clean")
GOLD_TELCO_PATH = os.path.join(GOLD_DIR, "telco_churn_ml")
