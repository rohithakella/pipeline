from pyspark.sql import SparkSession


def get_spark_session(app_name: str = "pipeline", env: str = "dev") -> SparkSession:
    builder = SparkSession.builder.appName(app_name)

    if env == "dev":
        builder = builder.master("local[*]")

    return builder.getOrCreate()
