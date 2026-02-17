import logging

from .spark_session import get_spark_session
from dataset import load_movielens

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)


def run():
    logger.info("Starting pipeline")
    spark = get_spark_session(app_name="pipeline", env="dev")

    try:
        logger.info("Loading MovieLens dataset from Hugging Face...")
        pdf = load_movielens()
        df = spark.createDataFrame(pdf)
        df.show()
        df.printSchema()
        logger.info("Pipeline completed successfully.")
    finally:
        spark.stop()
