import dlt 

'''Creating a Streaming Table - handles incremental data from the source'''

# @dlt.table(
#     name = "first_stream_table"
# )
# def first_stream_table():

#     df = spark.readStream.table("dlt.source.orders")
#     return df



'''Creating a Materialized View (useful for batch processing)'''

# @dlt.table(
#     name = "first_mat_view"
# )
# def first_mat_view():

#     df = spark.read.table("dlt.source.orders")
#     return df


'''Creating a Batch View'''

# @dlt.view(
#     name = "first_batch_view"
# )
# def first_batch_view():

#     df = spark.read.table("dlt.source.orders")
#     return df 



'''Creating a Streaming View'''

# @dlt.view(
#     name = "first_stream_view"
# )
# def first_stream_view():

#     df = spark.readStream.table("dlt.source.orders")
#     return df 

    