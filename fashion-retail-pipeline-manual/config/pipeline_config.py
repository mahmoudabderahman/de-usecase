# config/pipeline_config.py
# Central configuration for the manual deployment.
#
# Unity Catalog structure (created manually in Databricks UI):
#
#   Catalog : fashion-retail-manual
#   ├── Schema : raw
#   │   └── Volume : raw_data          ← source files uploaded here
#   ├── Schema : bronze                ← raw Delta tables, no transformation
#   ├── Schema : silver                ← cleansed and flagged tables
#   └── Schema : gold                  ← star schema + data product
#
# How paths work in Unity Catalog:
#   - Tables  → referenced as:  catalog.schema.table_name
#   - Volumes → files live at:  /Volumes/catalog/schema/volume_name/filename

# ── Catalog & schema names ────────────────────────────────────────────────────
CATALOG = "fashion-retail-manual"

SCHEMA_RAW    = f"`{CATALOG}`.raw"
SCHEMA_BRONZE = f"`{CATALOG}`.bronze"
SCHEMA_SILVER = f"`{CATALOG}`.silver"
SCHEMA_GOLD   = f"`{CATALOG}`.gold"

# ── Volume path (where raw files are stored) ──────────────────────────────────
# Files are accessed via the /Volumes/ path — no DBFS needed.
RAW_VOLUME = f"/Volumes/{CATALOG}/raw/raw_data"

RAW_PATHS = {
    "sales":       f"{RAW_VOLUME}/sales_modified.csv",
    "products":    f"{RAW_VOLUME}/products_modified.json",
    "store":       f"{RAW_VOLUME}/store_modified.csv",
    "category":    f"{RAW_VOLUME}/category_modified.csv",
    "subcategory": f"{RAW_VOLUME}/subcategory_modified.csv",
}

# ── Bronze table references (Unity Catalog 3-part names) ─────────────────────
# Tables are written via spark.write.saveAsTable() using these names.
# Delta files are managed by Unity Catalog — no manual path needed.
BRONZE = {
    "sales":       f"`{CATALOG}`.bronze.sales",
    "products":    f"`{CATALOG}`.bronze.products",
    "store":       f"`{CATALOG}`.bronze.store",
    "category":    f"`{CATALOG}`.bronze.category",
    "subcategory": f"`{CATALOG}`.bronze.subcategory",
}

# ── Silver table references ───────────────────────────────────────────────────
SILVER = {
    "sales":               f"`{CATALOG}`.silver.sales",
    "products":            f"`{CATALOG}`.silver.products",
    "products_quarantine": f"`{CATALOG}`.silver.products_quarantine",
    "store":               f"`{CATALOG}`.silver.store",
    "category":            f"`{CATALOG}`.silver.category",
    "subcategory":         f"`{CATALOG}`.silver.subcategory",
}

# ── Gold table references ─────────────────────────────────────────────────────
GOLD = {
    "dim_date":           f"`{CATALOG}`.gold.dim_date",
    "dim_product":        f"`{CATALOG}`.gold.dim_product",
    "dim_store":          f"`{CATALOG}`.gold.dim_store",
    "fact_sales":         f"`{CATALOG}`.gold.fact_sales",
    "mart_sales_summary": f"`{CATALOG}`.gold.mart_sales_summary",
}

# ── DQ constants ──────────────────────────────────────────────────────────────
DEPRECATED_LABELS = frozenset({
    "deprecated", "archived", "legacy", "unknown",
    "n/a", "notapplicable", "not applicable",
    "misc", "miscellaneous", "sonstiges",
    "allyear", "whole year", "wholeyear",
})

MAX_STORE_SIZE_M2 = 99_999
VOLUME_TOLERANCE  = 0.05
SALES_DATE_MIN    = "2017-01-01"
SALES_DATE_MAX    = "2021-12-31"
