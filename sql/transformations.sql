-- Databricks / Spark SQL medallion transformations

-- Silver: cleansed orders
CREATE OR REPLACE TABLE silver_orders AS
SELECT
    CAST(order_id AS STRING) AS order_id,
    CAST(order_date AS DATE) AS order_date,
    INITCAP(TRIM(COALESCE(region, 'Unknown'))) AS region,
    CAST(customer_id AS STRING) AS customer_id,
    CAST(amount AS DECIMAL(12, 2)) AS amount
FROM bronze_orders
WHERE order_id IS NOT NULL
  AND customer_id IS NOT NULL
  AND CAST(amount AS DECIMAL(12, 2)) >= 0
QUALIFY ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY order_date DESC) = 1;

-- Gold: daily regional sales summary for BI reporting
CREATE OR REPLACE TABLE gold_daily_region_sales AS
SELECT
    order_date,
    region,
    COUNT(*) AS order_count,
    COUNT(DISTINCT customer_id) AS customer_count,
    SUM(amount) AS revenue,
    AVG(amount) AS average_order_value
FROM silver_orders
GROUP BY order_date, region;
