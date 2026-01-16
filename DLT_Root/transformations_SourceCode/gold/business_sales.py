import dlt 
from pyspark.sql.functions import *

# Creating a Materialized View 


@dlt.table(
    name="av_business_sales"
)
def av_business_sales():

    df_fact_sales = spark.read.table("fact_sales")
    df_dim_customers = spark.read.table("dim_customers")
    df_dim_products = spark.read.table("dim_products")
    
    df_join = df_fact_sales.join(df_dim_customers, df_fact_sales.customer_id==df_dim_customers.customer_id, "inner")\
                     .join(df_dim_products, df_fact_sales.product_id==df_dim_products.product_id, "inner")

    df_prun = df_join.select("region","category","total_amount")

    df_agg = df_prun.groupBy("region","category").agg(sum("total_amount").alias("total_sales"))

    return df_agg
