from pyspark.sql import DataFrame
from pyspark.sql import functions as F
from .config import SILVER_TELCO_PATH, GOLD_TELCO_PATH
from .spark_utils import get_spark

def run_gold() -> None:
    spark = get_spark("gold_telco")

    # 1. Read from Silver
    df_silver: DataFrame = spark.read.parquet(SILVER_TELCO_PATH)

    # 2. Feature engineering (simple)

    # tenure groups
    df = df_silver.withColumn(
        "tenure_group",
        F.when(F.col("tenure") <= 12, "0-1 year")
         .when((F.col("tenure") > 12) & (F.col("tenure") <= 24), "1-2 years")
         .when((F.col("tenure") > 24) & (F.col("tenure") <= 48), "2-4 years")
         .when((F.col("tenure") > 48) & (F.col("tenure") <= 60), "4-5 years")
         .otherwise("5+ years")
    )

    # Approx total revenue so far
    df = df.withColumn(
        "TotalRevenueApprox",
        F.col("MonthlyCharges") * F.col("tenure")
    )

    # 3. Label column for ML
    df = df.withColumn(
        "label",
        F.when(F.col("Churn") == "Yes", F.lit(1)).otherwise(F.lit(0))
    )

    # Optionally drop ID-like columns from Gold (or keep for explainability)
    cols_to_drop = ["ingestion_timestamp", "source_file"]
    for c in cols_to_drop:
        if c in df.columns:
            df = df.drop(c)

    # 4. Write Gold
    (
        df.write
        .mode("overwrite")
        .parquet(GOLD_TELCO_PATH)
    )

    print(f"Gold table written to: {GOLD_TELCO_PATH}")
    spark.stop()

if __name__ == "__main__":
    run_gold()
