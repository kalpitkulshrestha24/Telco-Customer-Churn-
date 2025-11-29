from pyspark.sql import DataFrame
from pyspark.sql import functions as F, types as T

from .config import BRONZE_TELCO_PATH, SILVER_TELCO_PATH
from .spark_utils import get_spark

def run_silver() -> None:
    spark = get_spark("silver_telco")

    # 1. Read from Bronze
    df_bronze: DataFrame = spark.read.parquet(BRONZE_TELCO_PATH)

    # 2. Basic cleaning

    # Trim spaces in string columns
    string_cols = [f.name for f in df_bronze.schema.fields if isinstance(f.dataType, T.StringType)]
    df = df_bronze
    for c in string_cols:
        df = df.withColumn(c, F.trim(F.col(c)))

    # Handle TotalCharges: blank -> null -> double
    df = df.withColumn(
        "TotalCharges",
        F.when(F.col("TotalCharges") == "", None).otherwise(F.col("TotalCharges"))
    )

    df = (
        df
        .withColumn("SeniorCitizen", F.col("SeniorCitizen").cast(T.IntegerType()))
        .withColumn("tenure", F.col("tenure").cast(T.IntegerType()))
        .withColumn("MonthlyCharges", F.col("MonthlyCharges").cast(T.DoubleType()))
        .withColumn("TotalCharges", F.col("TotalCharges").cast(T.DoubleType()))
    )

    # Normalize Yes/No style columns – just make sure values are consistent
    yes_no_cols = [
        "Partner", "Dependents", "PhoneService", "MultipleLines",
        "OnlineSecurity", "OnlineBackup", "DeviceProtection",
        "TechSupport", "StreamingTV", "StreamingMovies",
        "PaperlessBilling", "Churn"
    ]

    for c in yes_no_cols:
        if c in df.columns:
            df = df.withColumn(
                c,
                F.when(F.lower(F.col(c)) == "yes", F.lit("Yes"))
                 .when(F.lower(F.col(c)) == "no", F.lit("No"))
                 .otherwise(F.col(c))
            )

    # 3. Remove rows with missing critical fields
    df_clean = df.dropna(
        subset=["customerID", "tenure", "MonthlyCharges", "TotalCharges", "Churn"]
    )

    # 4. Write to Silver
    (
        df_clean.write
        .mode("overwrite")
        .parquet(SILVER_TELCO_PATH)
    )

    print(f"Silver table written to: {SILVER_TELCO_PATH}")
    spark.stop()

if __name__ == "__main__":
    run_silver()
