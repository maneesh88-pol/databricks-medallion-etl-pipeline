# Databricks Medallion ETL Pipeline

Portfolio project by **Maneesh Polavarapu** demonstrating a bronze → silver → gold ETL design for retail order data.

## What it shows
- Bronze ingestion of raw order records
- Silver cleansing: type casting, de-duplication, null handling, and data-quality checks
- Gold aggregation: daily revenue, order count, and average order value by region
- SQL versions of the silver/gold transformations for Databricks / Spark SQL
- Unit tests for the transformation logic

## Tech stack
Python, SQL, Databricks, Apache Spark / PySpark concepts, Delta Lake medallion architecture

## Run locally
```bash
python -m src.pipeline
python -m unittest discover -s tests
```

The sample data is synthetic and included only to demonstrate the pipeline.
