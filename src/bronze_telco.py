from pyspark.sql import DataFrame
from pyspark.sql import functions as F
from .config import RAW_TELCO_PATH, BRONZE_TELCO_PATH
from .spark_utils import get_spark

def run_bronze() -> None:
    spark = get_spark("bronze_telco")

    # 1. Read raw CSV
    df_raw: DataFrame = (
        spark.read
        .option("header", "true")
        .option("inferSchema", "true")
        .csv(RAW_TELCO_PATH)
    )

    # 2. Add ingestion metadata
    df_bronze = (
        df_raw
        .withColumn("ingestion_timestamp", F.current_timestamp())
        .withColumn("source_file", F.lit(RAW_TELCO_PATH))
    )

    # 3. Write to Bronze as parquet
    (
        df_bronze.write
        .mode("overwrite")                 # later can use append for new loads
        .parquet(BRONZE_TELCO_PATH)
    )

    print(f"Bronze table written to: {BRONZE_TELCO_PATH}")
    spark.stop()

if __name__ == "__main__":
    run_bronze()
