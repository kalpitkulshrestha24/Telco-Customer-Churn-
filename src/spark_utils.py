from pyspark.sql import SparkSession

def get_spark(app_name: str = "telco_churn_pipeline") -> SparkSession:
    spark = (
        SparkSession.builder
        .appName(app_name)
        .config("spark.sql.shuffle.partitions", "4")   # tune as needed
        .getOrCreate()
    )
    return spark
