# Gold layer: create a business-facing order summary.

from pyspark.sql import functions as F

BASE_PATH = "/Volumes/<catalog>/<schema>/<volume>/medallion_demo"
SILVER_PATH = f"{BASE_PATH}/tables/silver_orders"
GOLD_PATH = f"{BASE_PATH}/tables/gold_daily_order_summary"

silver_df = spark.read.format("delta").load(SILVER_PATH)

gold_df = (
    silver_df
    .groupBy("order_date", "status")
    .agg(
        F.countDistinct("order_id").alias("order_count"),
        F.sum("amount").alias("total_order_amount"),
        F.avg("amount").alias("average_order_amount")
    )
    .orderBy("order_date", "status")
)

(gold_df.write
    .format("delta")
    .mode("overwrite")
    .save(GOLD_PATH)
)

display(gold_df)
