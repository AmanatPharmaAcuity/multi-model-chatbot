"""
View full details of a specific chat session
Usage: python view_db_detail.py <session_id>
"""

import sqlite3
import sys
import os

DB_FILE = "chatdb.db"

if len(sys.argv) < 2:
    print("Usage: python view_db_detail.py <session_id>")
    sys.exit(1)

session_id = sys.argv[1]

if not os.path.exists(DB_FILE):
    print(f"❌ Database file '{DB_FILE}' not found!")
    sys.exit(1)

conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

cursor.execute("""
    SELECT id, created_by, created_at, updated_at, title, prompt, output, model
    FROM chat_sessions
    WHERE id = ?
""", (session_id,))

record = cursor.fetchone()

if not record:
    print(f"❌ Session with ID {session_id} not found!")
    conn.close()
    sys.exit(1)

id, created_by, created_at, updated_at, title, prompt, output, model = record

print(f"\n{'='*80}")
print(f"📝 Chat Session Details - ID: {id}")
print(f"{'='*80}\n")
print(f"Created By: {created_by}")
print(f"Created At: {created_at}")
print(f"Updated At: {updated_at}")
print(f"Title: {title or 'N/A'}")
print(f"Model: {model}")
print(f"\n{'─'*80}")
print(f"PROMPT:")
print(f"{'─'*80}")
print(prompt)
print(f"\n{'─'*80}")
print(f"OUTPUT:")
print(f"{'─'*80}")
print(output)
print(f"\n{'='*80}\n")

conn.close()

