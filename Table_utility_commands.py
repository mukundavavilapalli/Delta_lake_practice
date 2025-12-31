# Databricks notebook source
# MAGIC %sql
# MAGIC DESCRIBE delta.`/Volumes/delta_lake_cata/default/deltavol/schemaLevel/`
# MAGIC
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE EXTENDED delta.`/Volumes/delta_lake_cata/default/deltavol/schemaLevel/`;

# COMMAND ----------

# MAGIC %md
# MAGIC ## **Data Vesrioning**

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE HISTORY delta.`/Volumes/delta_lake_cata/default/deltavol/dmlsink/`

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM delta.`/Volumes/delta_lake_cata/default/deltavol/dmlsink/`

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM delta.`/Volumes/delta_lake_cata/default/deltavol/dmlsink/`
# MAGIC VERSION AS OF 1

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * from delta.`/Volumes/delta_lake_cata/default/deltavol/dmlsink/`
# MAGIC TIMESTAMP AS OF ('2025-12-27T13:45:27.000+00:00')

# COMMAND ----------

# MAGIC %sql
# MAGIC RESTORE TABLE delta.`/Volumes/delta_lake_cata/default/deltavol/dmlsink/`
# MAGIC VERSION AS OF 2

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE HISTORY delta.`/Volumes/delta_lake_cata/default/deltavol/dmlsink/`

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from delta.`/Volumes/delta_lake_cata/default/deltavol/dmlsink/`

# COMMAND ----------

# MAGIC %sql
# MAGIC RESTORE TABLE delta.`/Volumes/delta_lake_cata/default/deltavol/dmlsink/`
# MAGIC VERSION AS OF 4

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM delta.`/Volumes/delta_lake_cata/default/deltavol/dmlsink/`

# COMMAND ----------

# MAGIC %md
# MAGIC ## **Table properties**

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW TBLPROPERTIES delta_lake_cata.default.dlt1;

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW TBLPROPERTIES delta.`/Volumes/delta_lake_cata/default/deltavol/dmlsink/`

# COMMAND ----------

# Vacume Command to remove old data files which are not useful (we can delete files older than 7 days,using renain 0 hours we can also remove recent files  )

# COMMAND ----------

# MAGIC %sql
# MAGIC VACUUM delta.`/Volumes/delta_lake_cata/default/deltavol/dmlsink/` 
# MAGIC
# MAGIC VACUUM delta.`/Volumes/delta_lake_cata/default/deltavol/dmlsink/` RETAIN 0 HOURS

# COMMAND ----------

# MAGIC %md
# MAGIC # **Cloning**

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE HISTORY delta.`/Volumes/delta_lake_cata/default/deltavol/dmlsink/`

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE delta_lake_cata.default.cloned 
# MAGIC CLONE delta.`/Volumes/delta_lake_cata/default/deltavol/dmlsink/` VERSION AS OF 2

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM delta_lake_cata.default.cloned;

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE HISTORY delta_lake_cata.default.cloned

# COMMAND ----------

# MAGIC %md
# MAGIC ## **DEEP CLONING**

# COMMAND ----------



# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE delta.`/Volumes/delta_lake_cata/default/deltavol/cloned/`
# MAGIC CLONE delta.`/Volumes/delta_lake_cata/default/deltavol/dmlsink/` VERSION AS OF 2

# COMMAND ----------

# MAGIC %md
# MAGIC ## **SHALLOW CLONING**

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE delta.`/Volumes/delta_lake_cata/default/deltavol/scloned/`
# MAGIC SHALLOW CLONE delta.`/Volumes/delta_lake_cata/default/deltavol/dmlsink/` VERSION AS OF 2