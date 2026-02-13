Amazon Orders ETL Pipeline
A simple end‑to‑end ETL pipeline that extracts data from PostgreSQL, transforms it with pandas, and loads it into MySQL using idempotent UPSERT logic.
The source data was manually normalized in Excel and then loaded into a Postgres ERD before being used in this pipeline.
Workflow
Data Preparation
- Normalized raw CSV data in Excel
- Designed and populated a relational ERD in PostgreSQL
Extract
- Connects to PostgreSQL
- Runs a multi‑table JOIN to build a denormalized dataset
Transform
- Cleans column types
- Converts dates
- Prepares data for loading
Load
- Creates sales_data table in MySQL if missing
- Adds a unique constraint
- Performs UPSERTs to avoid duplicates
Tech Stack
- Python
- Pandas
- SQLAlchemy
- PostgreSQL
- MySQL
- python‑dotenv
