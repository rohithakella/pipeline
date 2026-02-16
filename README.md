# Pipeline

FAANG-style Spark data pipeline.

## Prerequisites

- Python >= 3.9
- Apache Spark (PySpark >= 3.5.0)

## Setup

```bash
# Activate the virtual environment
source .venv/bin/activate        # Linux/WSL
# or
.venv\Scripts\activate           # Windows

# Install dependencies
pip install -r requirements.txt

# Or install as an editable package (includes all dependencies from pyproject.toml)
pip install -e .          # core dependencies
pip install -e ".[dev]"   # core + dev dependencies (pytest)
```

## Usage

### Run the pipeline

```bash
# Via Makefile (Linux/WSL)
make run JOB=sample_job ENV=dev

# Or directly
cd src/main/python && python -m app.entrypoint --job sample_job --env dev

```

### Run tests

```bash
# Via Makefile (Linux/WSL)
make test

# Or directly
pytest tests/ -v
```

### Clean up

```bash
make clean
```

## Project Structure

```
pipeline/
├── src/main/python/
│   ├── app/              # Application entry point and Spark session
│   ├── jobs/             # Job definitions
│   ├── config/           # Configuration modules
│   ├── schemas/          # Data schemas
│   ├── transformations/  # Transformation logic
│   └── utils/            # Utility functions
├── tests/
│   ├── unit/             # Unit tests
│   └── integration/      # Integration tests
├── resources/
│   ├── dev/              # Dev environment config
│   └── prod/             # Prod environment config
├── Makefile
├── pyproject.toml
└── requirements.txt
```

> **Note:** The Makefile uses Linux commands, so it works best in WSL/Ubuntu. On Windows CMD/PowerShell, use the direct `python` and `pytest` commands instead.
