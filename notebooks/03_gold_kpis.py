from pyspark.sql.functions import *
from pyspark.sql.window import Window

sales_df = spark.table("dbacademy.default.sales_clean")
# Total sales by category
monthly_sales = (
    sales_df
    .groupBy(month("order_date").alias("month"))
    .agg(sum("sales").alias("total_sales"))
)
display(monthly_sales)

top_customers = (
    sales_df
    .groupBy("customer_name")
    .agg(sum("sales").alias("total_sales"))
    .orderBy(col("total_sales").desc())
)
display(top_customers)

category_sales = (
    sales_df
    .groupBy("category")
    .agg(sum("sales").alias("revenue"))
)
display(category_sales)


from pyspark.sql.window import Window
from pyspark.sql.functions import *
top_customers_state = (
    sales_df
    .groupBy("state", "customer_name")
    .agg(sum("sales").alias("total_sales"))
)
windowSpec = Window.partitionBy("state").orderBy(
    col("total_sales").desc()
)
ranked_customers = top_customers_state.withColumn(
    "rank",
    rank().over(windowSpec)
)
display(ranked_customers)