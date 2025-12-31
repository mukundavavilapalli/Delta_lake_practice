# Databricks notebook source
# MAGIC %md
# MAGIC # **Schema Enforcement**

# COMMAND ----------

data = [(6,"govindha",4000,1),(7,"suresh",6000,2)]
df = spark.createDataFrame(data,["Id","Name","Salary","uxp_col"])

# COMMAND ----------

#When we try to add extra columns to the source it fails automatically,A schema mismatch detected when writing to the Delta table 
df.write.format("delta").mode("append").save("/Volumes/delta_lake_cata/default/delta_lake_volume")

# COMMAND ----------

# MAGIC %md
# MAGIC # **Schema Evolution**

# COMMAND ----------

df.write.format("delta")\
    .mode("append")\
    .option("mergeSchema","true")\
    .save("/Volumes/delta_lake_cata/default/delta_lake_volume")

# COMMAND ----------

# MAGIC %md
# MAGIC # **Read Delt Data**

# COMMAND ----------

# MAGIC %md
# MAGIC ## **1.With Table**

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM delta_lake_cata.default.dlt2 limit 2;

# COMMAND ----------

# MAGIC %md
# MAGIC ## **2.Without Table**

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM delta.`/Volumes/delta_lake_cata/default/delta_lake_volume`;

# COMMAND ----------

data = [(8,"lak",4000,1),(9,"hyd",6000,2)]
df = spark.createDataFrame(data,["Id","Village","Hike","uxp_col"])

# COMMAND ----------

df.write.format("delta").mode("append").option("mergeSchema","true").save("/Volumes/delta_lake_cata/default/delta_lake_volume")

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM delta.`/Volumes/delta_lake_cata/default/delta_lake_volume`

# COMMAND ----------

# MAGIC %md
# MAGIC # **Schema Overwrite**

# COMMAND ----------

data = [(1,"lak",4000,1),(2,"hyd",6000,2)]
df = spark.createDataFrame(data,["Key","Village","Hike","uxp_col"])

# COMMAND ----------

# we have to overwrite both data and schema other wise it fails,just overwrite data gives faile
df.write.format("delta").mode("overwrite").save("/Volumes/delta_lake_cata/default/delta_lake_volume")

# COMMAND ----------

#overwrite schem also which is present separately in delta_log file along with data present separetly

df.write.format("delta").mode("overwrite").option("overwriteSchema","true").save("/Volumes/delta_lake_cata/default/delta_lake_volume")

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from delta.`/Volumes/delta_lake_cata/default/delta_lake_volume`

# COMMAND ----------

#Delta_log has all previous transaction even after overwrite and in delta folder we have all previous data (to mentain history)

spark.read.format("json").load("/Volumes/delta_lake_cata/default/delta_lake_volume/_delta_log/00000000000000000003.json")

# COMMAND ----------

df =spark.read.format("parquet").load("/Volumes/delta_lake_cata/default/delta_lake_volume/part-00000-4e14720b-a625-44ed-a0f9-8d34e0a94b18.c000.snappy.parquet")

display(df)