# Pipeline

Spark data pipeline.

## Prerequisites

- Python >= 3.9
- Apache Spark (PySpark >= 3.5.0)

## Setup

```bash
pip install -e .          # core dependencies
pip install -e ".[dev]"   # core + dev dependencies (pytest)
```

## Usage

### Run a job

```bash
pipeline --job sample_job --env dev
```

### Run tests

```bash
pytest tests/ -v
```

## Docker Usage

No local Java or Spark installation needed — just Docker.

### Build

```bash
docker compose build
```

### Run a job

```bash
docker compose run spark-job --job sample_job --env dev
```

### Run with custom arguments

```bash
docker compose run spark-job --job my_job --env prod
```

## Project Structure

```
pipeline/
├── src/main/python/
│   └── app/
│       ├── __init__.py        # Main entry point (CLI, job dispatch, logging)
│       └── spark_session.py   # Spark session factory
├── tests/
│   ├── unit/
│   └── integration/
├── resources/
│   ├── dev/config.yaml
│   └── prod/config.yaml
└── pyproject.toml
```

## Adding a new job

Create a module under `jobs/` with a `run(spark)` function:

```python
# src/main/python/jobs/my_job.py
from pyspark.sql import SparkSession

def run(spark: SparkSession):
    # your logic here
    pass
```

Then run it:

```bash
pipeline --job my_job --env dev
```
