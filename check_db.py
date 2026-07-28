import sqlite3

conn = sqlite3.connect("users_vulnerable.db")
cursor = conn.cursor()

print("Checking database...")

cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

print("Tables:", tables)

if ('users',) in tables:
    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()

    print(f"\nTotal Users: {len(rows)}")

    for row in rows:
        print(row)
else:
    print("\nERROR: users table does not exist!")

conn.close()