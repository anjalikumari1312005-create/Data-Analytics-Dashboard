from services.analytics import generate_analytics
from database.db import initialize_database, save_analytics, fetch_data

# Initialize database
initialize_database()

# Generate processed data
df = generate_analytics()

# Save data
save_analytics(df)

# Fetch saved records
records = fetch_data()

print("\nDATABASE CONNECTION SUCCESSFUL!")

print("Total records saved:", len(records))

print("\nSAVED DATABASE RECORDS:")

for record in records:
    print(record)