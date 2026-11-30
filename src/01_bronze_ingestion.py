# Bronze layer: ingest source JSON as-is into a Delta table.
# Configure these paths for your Databricks workspace before running.

from pyspark.sql import functions as F

BASE_PATH = "/Volumes/<catalog>/<schema>/<volume>/medallion_demo"
SOURCE_PATH = f"{BASE_PATH}/source/orders_sample.json"
BRONZE_PATH = f"{BASE_PATH}/tables/bronze_orders"

raw_df = (
    spark.read
    .option("multiLine", "false")
    .json(SOURCE_PATH)
    .withColumn("_ingested_at", F.current_timestamp())
    .withColumn("_source_file", F.input_file_name())
)

(raw_df.write
    .format("delta")
    .mode("overwrite")
    .save(BRONZE_PATH)
)

print(f"Bronze rows written: {raw_df.count()}")
