# Training Events BigQuery Project

This project generates synthetic training events data and loads it into Google BigQuery for analysis.

## 📁 Project Structure

```
Data Engineering/
├── training_events.py          # Data generation script
├── bq_loader.py               # BigQuery data loader
├── bq_config.py               # BigQuery configuration
├── bq_schema.json             # BigQuery schema definition
├── setup_bigquery.py          # Setup and authentication script
├── service_account_template.json # Service account key template
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
# Activate virtual environment
source venv/bin/activate

# Install required packages
pip install -r requirements.txt
```

### 2. Set Up Google Cloud Authentication

1. **Create a Google Cloud Project** (if you don't have one)
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create a new project or select existing one

2. **Enable BigQuery API**
   - Navigate to APIs & Services > Library
   - Search for "BigQuery API" and enable it

3. **Create Service Account**
   - Go to IAM & Admin > Service Accounts
   - Click "Create Service Account"
   - Name: `bigquery-service-account`
   - Grant roles: `BigQuery Admin`, `BigQuery Data Editor`

4. **Generate Service Account Key**
   - Click on the service account
   - Go to "Keys" tab
   - Click "Add Key" > "Create new key" > "JSON"
   - Download and save as `service_account_key.json` in project root

5. **Update Project ID**
   - Edit `bq_config.py`
   - Replace `'your-project-id'` with your actual Google Cloud Project ID

### 3. Run Setup

```bash
python setup_bigquery.py
```

### 4. Load Data to BigQuery

```bash
python bq_loader.py
```

## 📊 Data Schema

The training events data includes:

| Field | Type | Description |
|-------|------|-------------|
| `user_id` | STRING | Unique identifier for each user |
| `event_type` | STRING | Type of event (opened_email, clicked_link, etc.) |
| `event_timestamp` | TIMESTAMP | When the event occurred |

### Event Types
- `opened_email`
- `clicked_link`
- `completed_quiz`
- `viewed_video`
- `downloaded_resource`
- `attended_webinar`
- `submitted_feedback`
- `started_course`
- `finished_lesson`
- `took_assessment`
- `joined_community`
- `shared_content`
- `bookmarked_resource`
- `rated_course`
- `enrolled_program`

## 🔧 Configuration

### BigQuery Settings (`bq_config.py`)
- **Project ID**: Your Google Cloud Project ID
- **Dataset**: `training_events`
- **Table**: `user_events`
- **Location**: US (configurable)

### Data Generation (`training_events.py`)
- **Users**: 67 unique users
- **Events per user**: 3-15 events
- **Date range**: Last 6 months
- **Total events**: ~400-1000 events

## 📈 Usage Examples

### Generate Data Only
```python
from training_events import generate_user_events

# Generate data
df = generate_user_events(num_users=100, min_events_per_user=5, max_events_per_user=20)

# Save to CSV
df.to_csv('my_events.csv', index=False)
```

### Load to BigQuery
```python
from bq_loader import load_data_to_bigquery

# Load DataFrame to BigQuery
load_data_to_bigquery(df, write_disposition='WRITE_APPEND')
```

### Query Data
```python
from bq_loader import query_sample_data, get_table_stats

# Get sample data
query_sample_data(limit=10)

# Get table statistics
get_table_stats()
```

## 🛠️ Troubleshooting

### Common Issues

1. **Authentication Error**
   ```
   google.auth.exceptions.DefaultCredentialsError
   ```
   - Ensure `service_account_key.json` exists
   - Check `GOOGLE_APPLICATION_CREDENTIALS` environment variable

2. **Permission Denied**
   ```
   google.api_core.exceptions.Forbidden
   ```
   - Verify service account has BigQuery Admin role
   - Check project ID is correct

3. **Table Not Found**
   ```
   google.cloud.exceptions.NotFound
   ```
   - Run `python setup_bigquery.py` to create dataset/table
   - Check dataset and table names in `bq_config.py`

### Environment Variables

```bash
# Set service account key path
export GOOGLE_APPLICATION_CREDENTIALS="path/to/service_account_key.json"

# Set project ID
export GOOGLE_CLOUD_PROJECT="your-project-id"
```

## 📋 Requirements

- Python 3.8+
- Google Cloud Project with BigQuery enabled
- Service account with BigQuery permissions

## 🔗 Useful Links

- [BigQuery Python Client Documentation](https://googleapis.dev/python/bigquery/latest/)
- [Google Cloud Authentication](https://cloud.google.com/docs/authentication)
- [BigQuery SQL Reference](https://cloud.google.com/bigquery/docs/reference/standard-sql)

## 📝 License

This project is for educational purposes.
# dataform-report
