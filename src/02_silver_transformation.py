# Silver layer: standardize types and remove invalid order records.

from pyspark.sql import functions as F

BASE_PATH = "/Volumes/<catalog>/<schema>/<volume>/medallion_demo"
BRONZE_PATH = f"{BASE_PATH}/tables/bronze_orders"
SILVER_PATH = f"{BASE_PATH}/tables/silver_orders"

bronze_df = spark.read.format("delta").load(BRONZE_PATH)

silver_df = (
    bronze_df
    .withColumn("order_id", F.col("order_id").cast("long"))
    .withColumn("customer_id", F.col("customer_id").cast("long"))
    .withColumn("order_date", F.to_date("order_date"))
    .withColumn("amount", F.col("amount").cast("decimal(12,2)"))
    .withColumn("status", F.lower(F.trim("status")))
    .filter(F.col("order_id").isNotNull())
    .filter(F.col("customer_id").isNotNull())
    .filter(F.col("amount") >= 0)
    .dropDuplicates(["order_id"])
)

(silver_df.write
    .format("delta")
    .mode("overwrite")
    .save(SILVER_PATH)
)

print(f"Silver rows written: {silver_df.count()}")
