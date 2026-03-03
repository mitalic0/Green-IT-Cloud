
# from pyspark.sql.functions import avg
#
#regional_stats = clean_df.groupBy("region").agg(
#    avg("carbon_intensity").alias("avg_carbon_intensity")
#)
#regional_stats.show()

from pyspark.sql import SparkSession
from pyspark.sql.functions import avg
from preprocessing import preprocess_data

spark = SparkSession.builder.appName("RegionalAnalysis").getOrCreate()

clean_df = preprocess_data(spark)

regional_stats = clean_df.groupBy("region").agg(
    avg("carbon_intensity").alias("avg_carbon_intensity")
)

regional_stats.show()