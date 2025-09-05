#!/usr/bin/env python3
"""
Training Events Data Generator

This script generates a table with user events data using the Faker library.
It creates 67 users with multiple event entries each, including:
- user_id: Unique identifier for each user
- event_type: Various event types like "opened_email", "clicked_link", "completed_quiz"
- event_timestamp: Timestamp when the event occurred
"""

import pandas as pd
from faker import Faker
import random
from datetime import datetime, timedelta
import uuid

# Initialize Faker
fake = Faker()

# Define event types
EVENT_TYPES = [
    "opened_email",
    "clicked_link", 
    "completed_quiz",
    "viewed_video",
    "downloaded_resource",
    "attended_webinar",
    "submitted_feedback",
    "started_course",
    "finished_lesson",
    "took_assessment",
    "joined_community",
    "shared_content",
    "bookmarked_resource",
    "rated_course",
    "enrolled_program"
]

def generate_user_events(num_users=67, min_events_per_user=3, max_events_per_user=15):
    """
    Generate user events data for the specified number of users.
    
    Args:
        num_users (int): Number of unique users to generate
        min_events_per_user (int): Minimum number of events per user
        max_events_per_user (int): Maximum number of events per user
    
    Returns:
        pandas.DataFrame: DataFrame with user events data
    """
    
    events_data = []
    
    # Generate unique user IDs
    user_ids = [str(uuid.uuid4()) for _ in range(num_users)]
    
    # Set date range for events (last 6 months)
    end_date = datetime.now()
    start_date = end_date - timedelta(days=180)
    
    for user_id in user_ids:
        # Random number of events for this user
        num_events = random.randint(min_events_per_user, max_events_per_user)
        
        # Generate events for this user
        for _ in range(num_events):
            event_type = random.choice(EVENT_TYPES)
            
            # Generate random timestamp within the date range
            event_timestamp = fake.date_time_between(
                start_date=start_date,
                end_date=end_date
            )
            
            events_data.append({
                'user_id': user_id,
                'event_type': event_type,
                'event_timestamp': event_timestamp
            })
    
    # Create DataFrame
    df = pd.DataFrame(events_data)
    
    # Sort by user_id and timestamp for better organization
    df = df.sort_values(['user_id', 'event_timestamp']).reset_index(drop=True)
    
    return df

def main():
    """Main function to generate and save the training events data."""
    
    print("Generating training events data...")
    print(f"Creating 67 users with multiple event entries each...")
    
    # Generate the data
    events_df = generate_user_events(
        num_users=67,
        min_events_per_user=3,
        max_events_per_user=15
    )
    
    # Display basic statistics
    print(f"\nGenerated {len(events_df)} total events")
    print(f"Number of unique users: {events_df['user_id'].nunique()}")
    print(f"Date range: {events_df['event_timestamp'].min()} to {events_df['event_timestamp'].max()}")
    
    # Show event type distribution
    print(f"\nEvent type distribution:")
    event_counts = events_df['event_type'].value_counts()
    for event_type, count in event_counts.items():
        print(f"  {event_type}: {count}")
    
    # Show events per user statistics
    events_per_user = events_df.groupby('user_id').size()
    print(f"\nEvents per user statistics:")
    print(f"  Min events per user: {events_per_user.min()}")
    print(f"  Max events per user: {events_per_user.max()}")
    print(f"  Average events per user: {events_per_user.mean():.2f}")
    
    # Save to CSV
    csv_filename = "training_events.csv"
    events_df.to_csv(csv_filename, index=False)
    print(f"\nData saved to {csv_filename}")
    
    # Display first few rows
    print(f"\nFirst 10 rows of generated data:")
    print(events_df.head(10).to_string(index=False))
    
    return events_df

if __name__ == "__main__":
    # Generate the data
    events_data = main()
    
    # Optional: Display some sample data for verification
    print(f"\nSample data for first user:")
    first_user_id = events_data['user_id'].iloc[0]
    first_user_events = events_data[events_data['user_id'] == first_user_id]
    print(first_user_events.to_string(index=False))
