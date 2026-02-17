import logging

from .spark_session import get_spark_session

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)


def run():
    logger.info("Starting pipeline")
    spark = get_spark_session(app_name="pipeline", env="dev")

    try:
        df = spark.createDataFrame([("Hello World",)], ["message"])
        df.show()
        logger.info("Pipeline completed successfully.")
    finally:
        spark.stop()
