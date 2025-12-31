# Databricks notebook source
from delta.tables import DeltaTable,IdentityGenerator
from pyspark.sql.functions import *
from pyspark.sql.types import *

# COMMAND ----------

# MAGIC %md
# MAGIC # **Create Delta Table**

# COMMAND ----------

# MAGIC %md
# MAGIC ## **1.Using Sql API**

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE delta_lake_cata.default.sql_table(
# MAGIC   Id INT,
# MAGIC   Name STRING
# MAGIC )

# COMMAND ----------

# MAGIC %md
# MAGIC ##** 2.Using Delta API**

# COMMAND ----------


DeltaTable.createIfNotExists(spark)\
    .tableName("delta_lake_cata.default.delta_api_table")\
    .addColumn("id" ,"INT")\
    .addColumn("Name","STRING")\
    .execute()

# COMMAND ----------

# MAGIC %sql
# MAGIC DROP TABLE delta_lake_cata.default.delta_api_table

# COMMAND ----------

# MAGIC %md
# MAGIC # **Generated Columns**

# COMMAND ----------

# MAGIC %md
# MAGIC ##** Identity Generator**

# COMMAND ----------

DeltaTable.createIfNotExists(spark)\
    .tableName("delta_lake_cata.default.dlt1")\
    .addColumn("a_id", dataType = LongType(),generatedAlwaysAs = IdentityGenerator())\
    .addColumn("Name",dataType = StringType())\
    .execute()

# COMMAND ----------

# MAGIC %sql
# MAGIC insert into delta_lake_cata.default.dlt1(Name)
# MAGIC values 
# MAGIC ("mukunda"),
# MAGIC ("raju")

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from delta_lake_cata.default.dlt1;

# COMMAND ----------

# MAGIC %sql
# MAGIC insert into delta_lake_cata.default.dlt1(Name)
# MAGIC values ("gopal"),("ganesh");

# COMMAND ----------

# MAGIC %md
# MAGIC ## **Computed Columns**

# COMMAND ----------

DeltaTable.createIfNotExists(spark)\
    .tableName("delta_lake_cata.default.dlt2")\
    .addColumn("Id","INT")\
    .addColumn("Name","STRING")\
    .addColumn("Salary","INT")\
    .addColumn("Day","TIMESTAMP")\
    .addColumn("year","INT",generatedAlwaysAs ="YEAR(Day)")\
    .addColumn("Bonus","INT",generatedAlwaysAs ="CAST((Salary * 0.1) AS INT)")\
    .execute()

# COMMAND ----------

# MAGIC %sql
# MAGIC insert into delta_lake_cata.default.dlt2(Id,Name,Salary,Day)
# MAGIC values (3,"rajaram",500,'2025-12-26 10:30:00.123');