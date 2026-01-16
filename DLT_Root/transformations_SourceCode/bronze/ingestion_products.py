import dlt 


# Products Rules
product_rules = {
    "rule 1" : "product_id IS NOT NULL",
    "rule 2" : "price >= 0"
}


# Ingesting products 

@dlt.table(
    name = "products_stg"
)
@dlt.expect_all(product_rules)
def products_stg():
    df = spark.readStream.table("dlt.source.products")
    return df 