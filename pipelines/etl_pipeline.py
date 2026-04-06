from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("DataLakeETL").getOrCreate()

# Bronze Layer
bronze_df = spark.read.json("data/sample-data/input.json")
bronze_df.write.format("delta").mode("overwrite").save("data/bronze")

# Silver Layer
silver_df = bronze_df.dropDuplicates()
silver_df.write.format("delta").mode("overwrite").save("data/silver")

# Gold Layer
gold_df = silver_df.groupBy("category").count()
gold_df.write.format("delta").mode("overwrite").save("data/gold")
