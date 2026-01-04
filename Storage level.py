# Databricks notebook source
# MAGIC %md
# MAGIC Note: For managed objects The location closer to the object have higer preioritry(Data stored in that location)

# COMMAND ----------

# MAGIC %md
# MAGIC # **Metastore Level Storage**
# MAGIC -Metastore is attached to the data lake
# MAGIC -Unity cataloag is managed
# MAGIC -Schema is managed
# MAGIC -Object is managed

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE CATALOG IF NOT EXISTS managed_catalog;
# MAGIC
# MAGIC CREATE SCHEMA IF NOT EXISTS managed_catalog.managed_schema;
# MAGIC
# MAGIC CREATE TABLE IF NOT EXISTS managed_catalog.managed_schema.managed_table(
# MAGIC   Id INT,
# MAGIC   Name STRING
# MAGIC );
# MAGIC
# MAGIC INSERT INTO managed_catalog.managed_schema.managed_table
# MAGIC VALUES(1,'mukunda'),(2,'raju');
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC # **Catalog Level Storage**
# MAGIC -Metastore is attached to the data lake
# MAGIC -Unity cataloag is attached to the data lake
# MAGIC -Schema is managed
# MAGIC -Object is managed

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE CATALOG IF NOT EXISTS external_cataloag
# MAGIC MANAGED LOCATION 'abfss://enriched@unitycatadatalake.dfs.core.windows.net/';
# MAGIC
# MAGIC CREATE SCHEMA IF NOT EXISTS external_cataloag.managed_schema;
# MAGIC
# MAGIC CREATE TABLE IF NOT EXISTS external_cataloag.managed_schema.managed_table(
# MAGIC   Id INT,
# MAGIC   Name STRING
# MAGIC );
# MAGIC
# MAGIC INSERT INTO external_cataloag.managed_schema.managed_table
# MAGIC VALUES(1,'mukunda'),(2,'raju');

# COMMAND ----------

# MAGIC %md
# MAGIC # **Schema Level Storage**
# MAGIC -Metastore is attached to the data lake
# MAGIC -Unity cataloag is attached to the data lake
# MAGIC -Schema is cataloag is attached to the data lake
# MAGIC -Object is managed

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE CATALOG IF NOT EXISTS external_cataloag
# MAGIC MANAGED LOCATION 'abfss://enriched@unitycatadatalake.dfs.core.windows.net/';
# MAGIC
# MAGIC CREATE SCHEMA IF NOT EXISTS external_cataloag.external_schema
# MAGIC MANAGED LOCATION 'abfss://enriched@unitycatadatalake.dfs.core.windows.net/Schema';
# MAGIC
# MAGIC CREATE TABLE IF NOT EXISTS external_cataloag.external_schema.managed_table(
# MAGIC   Id INT,
# MAGIC   Name STRING
# MAGIC );
# MAGIC
# MAGIC INSERT INTO external_cataloag.external_schema.managed_table
# MAGIC VALUES(1,'mukunda'),(2,'raju');

# COMMAND ----------

# MAGIC %md
# MAGIC **Drop and Undrop managed Tables**
# MAGIC Note: when we drop a managed table actuially it drop both meta data and actually (Because managed tables completely managed by databricks so it can delete actuall data also (but it has lates feature undrop table command so it hold actuall data for 7 days for undrop later it removes data), but for external tables data stored separately so even we delete table data wont delete from cloud location ,it still exist for ever)

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM managed_catalog.managed_schema.managed_table;

# COMMAND ----------

# MAGIC %sql
# MAGIC DROP TABLE managed_catalog.managed_schema.managed_table;

# COMMAND ----------

# MAGIC %sql
# MAGIC UNDROP TABLE managed_catalog.managed_schema.managed_table;

# COMMAND ----------

# MAGIC %md
# MAGIC # **External Tables**

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE CATALOG IF NOT EXISTS external_cataloag
# MAGIC MANAGED LOCATION 'abfss://enriched@unitycatadatalake.dfs.core.windows.net/';
# MAGIC
# MAGIC CREATE SCHEMA IF NOT EXISTS external_cataloag.external_schema
# MAGIC MANAGED LOCATION 'abfss://enriched@unitycatadatalake.dfs.core.windows.net/Schema';
# MAGIC
# MAGIC CREATE TABLE IF NOT EXISTS external_cataloag.external_schema.external_table(
# MAGIC   Id INT,
# MAGIC   Name STRING
# MAGIC )
# MAGIC LOCATION 'abfss://enriched@unitycatadatalake.dfs.core.windows.net/Table';
# MAGIC
# MAGIC INSERT INTO external_cataloag.external_schema.external_table
# MAGIC VALUES(1,'mukunda'),(2,'raju');

# COMMAND ----------

df = spark.read.format('delta').load('abfss://enriched@unitycatadatalake.dfs.core.windows.net/Table')
display(df)

# COMMAND ----------

df.write.csv('abfss://enriched@unitycatadatalake.dfs.core.windows.net/volume')

# COMMAND ----------

# MAGIC %md
# MAGIC # **Volums**

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE EXTERNAL VOLUME IF NOT EXISTS external_cataloag.external_schema.external_volume
# MAGIC LOCATION 'abfss://enriched@unitycatadatalake.dfs.core.windows.net/volume' 

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM csv.`abfss://enriched@unitycatadatalake.dfs.core.windows.net/volume`