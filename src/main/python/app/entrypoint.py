import argparse
import importlib
import sys

from app.spark_session import get_spark_session


def main():
    parser = argparse.ArgumentParser(description="Pipeline - Spark Job Runner")
    parser.add_argument("--job", required=True, help="Job module name under jobs package")
    parser.add_argument("--env", default="dev", choices=["dev", "staging", "prod"])
    args = parser.parse_args()

    spark = get_spark_session(app_name=f"pipeline.{args.job}", env=args.env)

    try:
        job_module = importlib.import_module(f"jobs.{args.job}")
        job_module.run(spark)
    except ModuleNotFoundError:
        print(f"Job 'jobs.{args.job}' not found.")
        sys.exit(1)
    finally:
        spark.stop()


if __name__ == "__main__":
    main()
