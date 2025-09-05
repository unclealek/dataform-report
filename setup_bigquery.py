#!/usr/bin/env python3
"""
BigQuery Setup Script
Helps set up BigQuery project and authentication
"""

import os
import json
from google.cloud import bigquery
from google.oauth2 import service_account

def setup_environment():
    """Set up environment variables for BigQuery."""
    
    print("🔧 Setting up BigQuery environment...")
    
    # Check if service account key exists
    service_account_path = "service_account_key.json"
    
    if not os.path.exists(service_account_path):
        print(f"❌ Service account key not found at {service_account_path}")
        print("📝 Please follow these steps:")
        print("1. Go to Google Cloud Console")
        print("2. Navigate to IAM & Admin > Service Accounts")
        print("3. Create a new service account or use existing one")
        print("4. Generate a JSON key and save it as 'service_account_key.json'")
        print("5. Grant the service account BigQuery Admin role")
        return False
    
    # Set environment variable
    os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = service_account_path
    print(f"✅ Service account key found at {service_account_path}")
    
    return True

def test_bigquery_connection():
    """Test BigQuery connection and permissions."""
    
    try:
        client = bigquery.Client()
        print(f"✅ Connected to BigQuery project: {client.project}")
        
        # Test basic query
        query = "SELECT 1 as test"
        query_job = client.query(query)
        results = query_job.result()
        
        print("✅ BigQuery connection test successful")
        return True
        
    except Exception as e:
        print(f"❌ BigQuery connection failed: {e}")
        return False

def create_project_structure():
    """Create the BigQuery dataset and table structure."""
    
    try:
        from bq_config import get_bigquery_client, create_dataset_if_not_exists, create_table_if_not_exists
        
        client = get_bigquery_client()
        
        # Create dataset
        create_dataset_if_not_exists(client)
        
        # Create table
        create_table_if_not_exists(client)
        
        print("✅ BigQuery project structure created successfully")
        return True
        
    except Exception as e:
        print(f"❌ Failed to create project structure: {e}")
        return False

def main():
    """Main setup function."""
    
    print("🚀 BigQuery Project Setup")
    print("=" * 50)
    
    # Step 1: Environment setup
    if not setup_environment():
        return
    
    # Step 2: Test connection
    if not test_bigquery_connection():
        return
    
    # Step 3: Create project structure
    if not create_project_structure():
        return
    
    print("\n🎉 Setup complete! You can now run:")
    print("   python bq_loader.py")
    print("\n📋 Next steps:")
    print("1. Update PROJECT_ID in bq_config.py")
    print("2. Run: python bq_loader.py")

if __name__ == "__main__":
    main()
