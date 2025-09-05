#!/usr/bin/env python3
"""
BigQuery Configuration
Configuration settings for BigQuery operations
"""

import os
from google.cloud import bigquery

# BigQuery Configuration
PROJECT_ID = os.getenv('GOOGLE_CLOUD_PROJECT', 'your-project-id')
DATASET_ID = 'training_events'
TABLE_ID = 'user_events'

# Full table reference
TABLE_REF = f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"

# Schema definition
SCHEMA = [
    bigquery.SchemaField("user_id", "STRING", mode="REQUIRED"),
    bigquery.SchemaField("event_type", "STRING", mode="REQUIRED"),
    bigquery.SchemaField("event_timestamp", "TIMESTAMP", mode="REQUIRED"),
]

def get_bigquery_client():
    """Get BigQuery client with proper authentication."""
    return bigquery.Client(project=PROJECT_ID)

def create_dataset_if_not_exists(client):
    """Create dataset if it doesn't exist."""
    dataset_ref = client.dataset(DATASET_ID)
    
    try:
        client.get_dataset(dataset_ref)
        print(f"Dataset {DATASET_ID} already exists")
    except Exception:
        dataset = bigquery.Dataset(dataset_ref)
        dataset.location = "US"  # You can change this to your preferred location
        dataset = client.create_dataset(dataset, timeout=30)
        print(f"Created dataset {client.project}.{dataset.dataset_id}")

def create_table_if_not_exists(client):
    """Create table if it doesn't exist."""
    table_ref = client.dataset(DATASET_ID).table(TABLE_ID)
    
    try:
        client.get_table(table_ref)
        print(f"Table {TABLE_ID} already exists")
    except Exception:
        table = bigquery.Table(table_ref, schema=SCHEMA)
        table = client.create_table(table)
        print(f"Created table {table.project}.{table.dataset_id}.{table.table_id}")
