# Lessons from Dockerizing Spark Pipeline

## Docker with Apache Spark Base Image

### Image: `apache/spark:4.0.1-scala2.13-java21-python3-ubuntu`
- PySpark and py4j are **zipped** in `/opt/spark/python/lib/`, not installed as regular packages
  - `pyspark.zip`
  - `py4j-0.10.9.9-src.zip`
- Must add both zips to `PYTHONPATH` explicitly — `/opt/spark/python` alone won't work
- **Do NOT `pip install pyspark`** — it wastes time and disk. Use what's already in the image.

### `pip install` pitfalls in this image
- `pip install --target=<dir> /local/project/` only installs the package metadata, skips dependencies
- `pip install /local/project/` installs to site-packages but the console script (`entry_points`) lands in an unpredictable location not on `PATH`
- **Solution**: skip pip entirely. Set `PYTHONPATH` to your source dir + Spark's zip libs. Call `python3 -c "from app import run; run()"` directly.

### Final working PYTHONPATH
```
/opt/pipeline/src/main/python:/opt/spark/python/lib/pyspark.zip:/opt/spark/python/lib/py4j-0.10.9.9-src.zip
```

## Docker Optimization — Avoid Waste

### Volume-mount source code for dev
- Mount `./src/main/python` into the container so code changes are picked up instantly
- No rebuild needed for code changes — only rebuild when Dockerfile or base image changes

### Reuse containers
- `docker compose up --no-recreate` reuses existing container
- Set `container_name` in compose to have a stable, predictable container
- Bake flags into `Makefile` so user just types `make run`

### Minimize image rebuilds
- Don't use `--no-cache` by default — let Docker layer cache work
- Only `COPY` what's needed (source code, not `.git`, `.venv`, etc.)
- No `pip install` in Dockerfile = no download on every build
