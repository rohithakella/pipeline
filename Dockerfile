FROM apache/spark:4.0.1-scala2.13-java21-python3-ubuntu

COPY src/main/python/ /opt/pipeline/src/main/python/

USER root
RUN pip install datasets

ENV PYTHONPATH="/opt/pipeline/src/main/python:/opt/spark/python/lib/pyspark.zip:/opt/spark/python/lib/py4j-0.10.9.9-src.zip"

USER spark

EXPOSE 4040

ENTRYPOINT ["python3", "-c", "from app import run; run()"]
