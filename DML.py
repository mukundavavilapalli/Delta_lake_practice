# Databricks notebook source
# MAGIC %md
# MAGIC # **DML**

# COMMAND ----------

# MAGIC %md
# MAGIC ## **UPDATE**

# COMMAND ----------

data = [(1,"mukunda",1000,24),(2,"raju",2000,25),(3,"suresh",4000,23)]
df = spark.createDataFrame(data,["Id","Name","Salary","Age"])

# COMMAND ----------

df.write.format("delta").mode("append").save("/Volumes/delta_lake_cata/default/deltavol/dmlsink/")

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM delta.`/Volumes/delta_lake_cata/default/deltavol/dmlsink/`;

# COMMAND ----------

# MAGIC %sql
# MAGIC update delta.`/Volumes/delta_lake_cata/default/deltavol/dmlsink/`
# MAGIC set Salary = 5000 where Id = 1;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM delta.`/Volumes/delta_lake_cata/default/deltavol/dmlsink/`;

# COMMAND ----------

# MAGIC %md
# MAGIC ## **UPSERT (UPDATE + INSERT)**

# COMMAND ----------

data = [(2,"raju",5000,25),(4,"gopal",3000,25)]
df = spark.createDataFrame(data,["Id","Name","Salary","Age"])
df.display()

# COMMAND ----------

from delta.tables import DeltaTable
#delta API using merge command
dlt_obj = DeltaTable.forPath(spark,"/Volumes/delta_lake_cata/default/deltavol/dmlsink/")

dlt_obj.alias("trg").merge(df.alias("src"),"trg.Id = src.Id")\
    .whenMatchedUpdateAll()\
    .whenNotMatchedInsertAll()\
    .execute()


# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM delta.`/Volumes/delta_lake_cata/default/deltavol/dmlsink/`

# COMMAND ----------

# MAGIC %md
# MAGIC # **Schema Level Changes**

# COMMAND ----------

# MAGIC %md
# MAGIC ## **Delta Log Level schema changes **

# COMMAND ----------

df = spark.read.format("delta").load("/Volumes/delta_lake_cata/default/deltavol/dmlsink/")
df.write.format("delta").mode("append").save("/Volumes/delta_lake_cata/default/deltavol/schemaLevel/")

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from delta.`/Volumes/delta_lake_cata/default/deltavol/schemaLevel/`

# COMMAND ----------

# MAGIC %sql
# MAGIC alter table delta.`/Volumes/delta_lake_cata/default/deltavol/schemaLevel/`
# MAGIC rename column Name to UserName;

# COMMAND ----------

# MAGIC %sql
# MAGIC ALTER TABLE delta.`/Volumes/delta_lake_cata/default/deltavol/schemaLevel/`
# MAGIC SET TBLPROPERTIES (
# MAGIC   'delta.columnMapping.mode' = 'name'
# MAGIC );
# MAGIC
# MAGIC ALTER TABLE delta.`/Volumes/delta_lake_cata/default/deltavol/schemaLevel/`
# MAGIC RENAME COLUMN Name TO UserName;

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from delta.`/Volumes/delta_lake_cata/default/deltavol/schemaLevel/`

# COMMAND ----------

spark.read.format("json").load("/Volumes/delta_lake_cata/default/deltavol/schemaLevel/_delta_log/00000000000000000002.json")