from src.bronze_telco import run_bronze
from src.silver_telco import run_silver
from src.gold_telco import run_gold

if __name__ == "__main__":
    print("▶ Running Bronze layer...")
    run_bronze()

    print("▶ Running Silver layer...")
    run_silver()

    print("▶ Running Gold layer...")
    run_gold()

    print("✅ Pipeline finished successfully.")
