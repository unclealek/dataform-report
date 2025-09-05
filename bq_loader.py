#!/usr/bin/env python3
"""
BigQuery Data Loader
Loads training events data to BigQuery
"""

import pandas as pd
from google.cloud import bigquery
from google.cloud.exceptions import NotFound
import json
from bq_config import get_bigquery_client, create_dataset_if_not_exists, create_table_if_not_exists, TABLE_REF
from training_events import generate_user_events

def load_data_to_bigquery(df, write_disposition='WRITE_APPEND'):
    """
    Load DataFrame to BigQuery table.
    
    Args:
        df (pandas.DataFrame): DataFrame to load
        write_disposition (str): How to handle existing data
            - 'WRITE_APPEND': Add new data to existing table
            - 'WRITE_TRUNCATE': Replace all data in table
            - 'WRITE_EMPTY': Only write if table is empty
    """
    
    # Get BigQuery client
    client = get_bigquery_client()
    
    # Create dataset and table if they don't exist
    create_dataset_if_not_exists(client)
    create_table_if_not_exists(client)
    
    # Configure job
    job_config = bigquery.LoadJobConfig(
        write_disposition=write_disposition,
        schema_update_options=[
            bigquery.SchemaUpdateOption.ALLOW_FIELD_ADDITION,
            bigquery.SchemaUpdateOption.ALLOW_FIELD_RELAXATION
        ]
    )
    
    try:
        # Load data
        job = client.load_table_from_dataframe(
            df, 
            TABLE_REF, 
            job_config=job_config
        )
        
        # Wait for job to complete
        job.result()
        
        print(f"✅ Successfully loaded {len(df)} rows to {TABLE_REF}")
        
        # Get table info
        table = client.get_table(TABLE_REF)
        print(f"📊 Table now contains {table.num_rows} total rows")
        
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        raise

def query_sample_data(limit=10):
    """Query sample data from BigQuery table."""
    
    client = get_bigquery_client()
    
    query = f"""
    SELECT *
    FROM `{TABLE_REF}`
    ORDER BY event_timestamp DESC
    LIMIT {limit}
    """
    
    try:
        query_job = client.query(query)
        results = query_job.result()
        
        print(f"\n📋 Sample data from BigQuery:")
        print("-" * 80)
        
        for row in results:
            print(f"User ID: {row.user_id}")
            print(f"Event Type: {row.event_type}")
            print(f"Timestamp: {row.event_timestamp}")
            print("-" * 40)
            
    except Exception as e:
        print(f"❌ Error querying data: {e}")

def get_table_stats():
    """Get statistics about the BigQuery table."""
    
    client = get_bigquery_client()
    
    stats_query = f"""
    SELECT 
        COUNT(*) as total_events,
        COUNT(DISTINCT user_id) as unique_users,
        COUNT(DISTINCT event_type) as unique_event_types,
        MIN(event_timestamp) as earliest_event,
        MAX(event_timestamp) as latest_event
    FROM `{TABLE_REF}`
    """
    
    try:
        query_job = client.query(stats_query)
        results = query_job.result()
        
        for row in results:
            print(f"\n📈 Table Statistics:")
            print(f"Total Events: {row.total_events:,}")
            print(f"Unique Users: {row.unique_users:,}")
            print(f"Event Types: {row.unique_event_types}")
            print(f"Date Range: {row.earliest_event} to {row.latest_event}")
            
    except Exception as e:
        print(f"❌ Error getting stats: {e}")

def main():
    """Main function to generate and load data to BigQuery."""
    
    print("🚀 Starting BigQuery data loading process...")
    
    # Generate training events data
    print("\n📊 Generating training events data...")
    events_df = generate_user_events(
        num_users=67,
        min_events_per_user=3,
        max_events_per_user=15
    )
    
    print(f"Generated {len(events_df)} events for {events_df['user_id'].nunique()} users")
    
    # Load to BigQuery
    print(f"\n⬆️  Loading data to BigQuery...")
    load_data_to_bigquery(events_df, write_disposition='WRITE_APPEND')
    
    # Show sample data
    query_sample_data(limit=5)
    
    # Show table statistics
    get_table_stats()
    
    print(f"\n✅ BigQuery loading complete!")

if __name__ == "__main__":
    main()