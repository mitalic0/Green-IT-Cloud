
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("DailyEmissionsIngest").getOrCreate()
# Read the daily emissions dataset instead
df = spark.read.csv("data/daily_emissions.csv", header=True, inferSchema=True)
df.show()
