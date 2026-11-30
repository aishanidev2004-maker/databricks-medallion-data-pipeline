# Medallion architecture

## Bronze
Stores ingested source records with minimal changes. The starter adds ingestion timestamp and source-file metadata.

## Silver
Cleans and standardizes data types, filters invalid records, and removes duplicate order IDs.

## Gold
Aggregates cleaned orders by order date and status for downstream reporting.

## Data flow
`JSON source → Bronze Delta → Silver Delta → Gold Delta`

## Workspace-specific setup
The sample scripts use a placeholder Unity Catalog Volume path. Replace `<catalog>`, `<schema>`, and `<volume>` with names available in your workspace, then place `orders_sample.json` at the configured source path. These scripts use ordinary Spark batch reads; Auto Loader and managed Lakeflow pipelines are not configured in this starter.
