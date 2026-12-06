# Non-secret Unity Catalog layout. Committed and deployed with the bundle so the Databricks
# Job can read it. NEVER put tokens/keys here: credentials belong in .env (gitignored).
UC_CATALOG=databricks_medallion
UC_BRONZE_SCHEMA=bronze
UC_SILVER_SCHEMA=silver
UC_GOLD_SCHEMA=gold
UC_LANDING_VOLUME=landing
SOURCE_VOLUME_PATH=/Volumes/databricks_medallion/bronze/landing
