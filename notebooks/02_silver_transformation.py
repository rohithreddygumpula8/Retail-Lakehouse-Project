from pyspark.sql.functions import *
customers_df = spark.table("dbacademy.default.customers")
orders_df = spark.table("dbacademy.default.orders")
products_df = spark.table("dbacademy.default.products")
customers_clean = customers_df.dropDuplicates()
orders_clean = orders_df.dropDuplicates()

customers_clean = customers_clean.na.drop()
orders_clean = orders_clean.na.drop()


orders_clean = orders_clean.withColumn(
    "sales",
    col("sales").cast("double")
)
orders_clean = orders_clean.withColumn(
    "order_date",
    to_date(col("order_date"))
)
invalid_sales = orders_clean.filter(col("sales") < 0)

display(invalid_sales)
orders_clean = orders_clean.filter(col("sales") >= 0)
orders_clean = orders_clean.withColumn(
    "total_amount",
    col("quantity") * col("sales")
)

final_sales_df = (
    orders_clean.alias("o")
    .join(
        customers_clean.alias("c"),
        col("o.customer_id") == col("c.customer_id"),
        "inner"
    )
    .join(
        products_df.alias("p"),
        col("o.product_id") == col("p.product_id"),
        "inner"
    )
    .select(
        col("o.order_id"),
        col("o.customer_id"),
        col("c.customer_name"),
        col("c.city"),
        col("c.state"),
        col("o.product_id"),
        col("p.product_name"),
        col("p.category"),
        col("o.quantity"),
        col("o.sales"),
        col("o.total_amount"),
        col("o.order_date"),
        col("o.payment_method")
    )
)

display(final_sales_df)
customers_clean.write.mode("overwrite").saveAsTable(
    "dbacademy.default.customers_clean"
)
orders_clean.write.mode("overwrite").saveAsTable(
    "dbacademy.default.orders_clean"
)
final_sales_df.write.mode("overwrite").saveAsTable(
    "dbacademy.default.sales_clean"
)
