-- Schemas (layers) used in the DuckDB database.
-- raw     : data exactly as ingested from the source files (types fixed only)
-- (staging / marts are created later by dbt)
CREATE SCHEMA IF NOT EXISTS raw;
