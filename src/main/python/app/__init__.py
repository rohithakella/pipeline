import argparse
import importlib
import logging
import sys

from .spark_session import get_spark_session

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)


def main():
    parser = argparse.ArgumentParser(description="Pipeline - Spark Job Runner")
    parser.add_argument("--job", required=True, help="Job module name under jobs package")
    parser.add_argument("--env", default="dev", choices=["dev", "staging", "prod"])
    args = parser.parse_args()

    logger.info(f"Starting job: {args.job} | env: {args.env}")
    spark = get_spark_session(app_name=f"pipeline.{args.job}", env=args.env)

    try:
        job_module = importlib.import_module(f"jobs.{args.job}")
        job_module.run(spark)
        logger.info(f"Job '{args.job}' completed successfully.")
    except ModuleNotFoundError:
        logger.error(f"Job 'jobs.{args.job}' not found.")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Job '{args.job}' failed: {e}")
        sys.exit(1)
    finally:
        spark.stop()
