
# from pyspark.sql.functions import col

# clean_df = df.dropna().withColumn(
#     "carbon_intensity",
#     col("carbon_emissions_kg") / col("compute_hours")
# )
# clean_df.write.mode("overwrite").parquet("data/clean_data")

from pyspark.sql.functions import col

def preprocess_data(spark):
    df = spark.read.csv(
        "data/cloud_carbon_emissions.csv",
        header=True,
        inferSchema=True
    )

    clean_df = df.dropna().withColumn(
        "carbon_intensity",
        col("carbon_emissions_kg") / col("compute_hours")
    )

    return clean_df