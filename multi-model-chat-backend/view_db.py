"""
Simple script to view chat sessions from SQLite database
Run: python view_db.py
"""

import sqlite3
from datetime import datetime
import os

# Database file path
DB_FILE = "chatdb.db"

if not os.path.exists(DB_FILE):
    print(f"❌ Database file '{DB_FILE}' not found!")
    print("Make sure you've run the application at least once to create the database.")
    exit(1)

# Connect to database
conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

# Get total count
cursor.execute("SELECT COUNT(*) FROM chat_sessions")
total = cursor.fetchone()[0]

print(f"\n{'='*80}")
print(f"📊 Chat Sessions Database - Total Records: {total}")
print(f"{'='*80}\n")

if total == 0:
    print("No records found. Start chatting to create some sessions!")
else:
    # Get all records
    cursor.execute("""
        SELECT id, created_by, created_at, updated_at, title, 
               substr(prompt, 1, 50) as prompt_preview,
               substr(output, 1, 50) as output_preview,
               model
        FROM chat_sessions
        ORDER BY created_at DESC
        LIMIT 20
    """)
    
    records = cursor.fetchall()
    
    for record in records:
        id, created_by, created_at, updated_at, title, prompt_preview, output_preview, model = record
        
        print(f"ID: {id}")
        print(f"  Created By: {created_by}")
        print(f"  Created At: {created_at}")
        print(f"  Updated At: {updated_at}")
        print(f"  Title: {title or 'N/A'}")
        print(f"  Model: {model}")
        print(f"  Prompt: {prompt_preview}...")
        print(f"  Output: {output_preview}...")
        print(f"{'-'*80}")

# Get full details for a specific record
if total > 0:
    print("\n💡 To view full details of a specific record, run:")
    print("   python view_db_detail.py <record_id>")
    print("\nOr use the API endpoint: GET http://localhost:8000/api/sessions/<id>")

conn.close()

