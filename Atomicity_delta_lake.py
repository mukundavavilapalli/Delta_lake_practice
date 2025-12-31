# Databricks notebook source
# MAGIC %md
# MAGIC # ## **Delta Log**

# COMMAND ----------

data = [
    { "Id":1 , "Name":"mukunda", "Salary":3000},
    { "Id":2 , "Name":"ravi", "Salary":4000},
    { "Id":3 , "Name":"raju", "Salary":2000}
]

df = spark.createDataFrame(data,["Id","Name","Salary"])

# COMMAND ----------

df.write.format("delta").save("/Volumes/delta_lake_cata/default/delta_lake_volume")

# COMMAND ----------

data = [
    { "Id":4 , "Name":"gopal", "Salary":5000},
    { "Id":5 , "Name":"laxmi", "Salary":4000}
]

df_2 = spark.createDataFrame(data,["Id","Name","Salary"])

# COMMAND ----------

df_2.write.format("delta").mode("append").save("/Volumes/delta_lake_cata/default/delta_lake_volume")

# COMMAND ----------

df = spark.read.format("json").load("/Volumes/delta_lake_cata/default/delta_lake_volume/_delta_log/00000000000000000000.json")
display(df)