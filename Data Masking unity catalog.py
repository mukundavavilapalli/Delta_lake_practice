# Databricks notebook source
# MAGIC %md
# MAGIC # **Data Masking -Unity CataLog functions**

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE external_cataloag.external_schema.data_mask_tab(
# MAGIC   Id INT,
# MAGIC   Name STRING,
# MAGIC   Salary INT
# MAGIC );
# MAGIC
# MAGIC INSERT INTO external_cataloag.external_schema.data_mask_tab
# MAGIC VALUES (1,'Mukunda',1000),(2,'Raju',2000);
# MAGIC
# MAGIC SELECT * from external_cataloag.external_schema.data_mask_tab;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPlACE FUNCTION external_cataloag.external_schema.masking_fun2(salary STRING)
# MAGIC   RETURN CASE WHEN is_account_group_member('Admin') THEN salary ELSE '******' END;

# COMMAND ----------

# MAGIC %sql
# MAGIC ALTER TABLE external_cataloag.external_schema.data_mask_tab ALTER COLUMN Salary SET MASK external_cataloag.external_schema.masking_fun2;

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from external_cataloag.external_schema.data_mask_tab;