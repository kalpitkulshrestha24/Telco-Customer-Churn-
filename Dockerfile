FROM python:3.11-slim

# Install Java (required by PySpark / Spark)
RUN apt-get update && \
    apt-get install -y --no-install-recommends openjdk-17-jre-headless && \
    rm -rf /var/lib/apt/lists/*

# Set JAVA_HOME (common location for OpenJDK 17 on Debian)
ENV JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
ENV PATH="${JAVA_HOME}/bin:${PATH}"

WORKDIR /app

# If you have requirements.txt, keep this
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt || true

# Ensure PySpark is installed
RUN pip install --no-cache-dir pyspark

COPY . /app

CMD ["python", "main.py"]
