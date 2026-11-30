# Databricks Medallion Data Pipeline

## Overview

This project demonstrates how data can be processed and organized using the Medallion Architecture in Databricks. It uses PySpark and Delta Lake to move data through three layers: Bronze, Silver, and Gold.

The pipeline starts with raw order data, applies data cleaning and validation, and produces aggregated data that can be used for reporting and analysis.

## Technologies Used

- Databricks
- Python
- PySpark
- Delta Lake
- SQL
- Unity Catalog (storage configuration)

## Project Architecture

### 1. Bronze Layer – Data Ingestion
- Reads raw JSON order data.
- Stores the ingested records in Delta format.
- Adds ingestion timestamps and source-file information.

### 2. Silver Layer – Data Cleaning
- Converts columns into appropriate data types.
- Handles missing and invalid records.
- Removes duplicate order IDs.
- Standardizes order status values.

### 3. Gold Layer – Data Aggregation
- Groups orders by order date and status.
- Calculates order counts, total order amounts, and average order amounts.
- Produces structured data for reporting.

## Project Structure

```text
databricks-medallion-data-pipeline/
│
├── data/
│   └── orders_sample.json
│
├── src/
│   ├── 01_bronze_ingestion.py
│   ├── 02_silver_transformation.py
│   └── 03_gold_aggregation.py
│
├── docs/
│   └── architecture.md
│
├── .gitignore
└── README.md
```

## Execution Order

Run the Python scripts in the following order:

1. `01_bronze_ingestion.py`
2. `02_silver_transformation.py`
3. `03_gold_aggregation.py`

Before execution, configure the storage paths and catalog details for your Databricks workspace.

## What This Project Covers

- Medallion Architecture
- Batch data ingestion
- PySpark transformations
- Delta Lake storage
- Data quality checks
- Aggregations for analytics

## Notes

The scripts use workspace-specific placeholder paths that must be configured before running. The pipeline currently uses batch ingestion; Auto Loader and automated Lakeflow orchestration are not configured in this implementation.