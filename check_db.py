import sqlite3
import os

db_path = 'hrportal.db'

if not os.path.exists(db_path):
    print(f"Database file not found at: {db_path}")
    print("Current directory:", os.getcwd())
    print("\nFiles in current directory:")
    for f in os.listdir('.'):
        print(f"  - {f}")
    exit(1)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Get all table names
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

print("\nTables in database:")
for table in tables:
    print(f"  - {table[0]}")

# Try to query the user table
print("\n" + "="*70)
try:
    cursor.execute('SELECT id, username, email, is_admin FROM user LIMIT 10')
    rows = cursor.fetchall()
    
    if not rows:
        print("No users in database")
    else:
        print(f"{'ID':<5} {'Username':<20} {'Email':<30} {'Admin':<10}")
        print("-"*70)
        for row in rows:
            user_id, username, email, is_admin = row
            email_display = email if email else 'NOT SET'
            admin_display = 'YES' if is_admin else 'NO'
            print(f"{user_id:<5} {username:<20} {email_display:<30} {admin_display:<10}")
except Exception as e:
    print(f"Error querying user table: {e}")

conn.close()
