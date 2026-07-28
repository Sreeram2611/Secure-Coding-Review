"""
-------------------------------------------------------
Secure Coding Review Project
File: create_vulnerable_database.py

Purpose:
Creates a sample SQLite database for demonstrating
secure coding review.

NOTE:
Passwords are intentionally stored in plain text
for educational purposes. This database is ONLY
used by the vulnerable application.
-------------------------------------------------------
"""

import sqlite3
import os

DATABASE_NAME = "users_vulnerable.db"


def create_database():
    """Creates the SQLite database and sample users."""

    # Remove old database if it exists
    if os.path.exists(DATABASE_NAME):
        os.remove(DATABASE_NAME)
        print("[INFO] Existing database removed.")

    # Connect to SQLite
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    # Create Users Table
    cursor.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            full_name TEXT,
            email TEXT
        )
    """)

    # Sample Users
    users = [
        ("admin", "admin123", "System Administrator", "admin@example.com"),
        ("john", "john123", "John Smith", "john@example.com"),
        ("alice", "alice123", "Alice Johnson", "alice@example.com"),
        ("sreeram", "sree123", "Sreeram S P", "sreeram@example.com"),
    ]

    cursor.executemany("""
        INSERT INTO users (username, password, full_name, email)
        VALUES (?, ?, ?, ?)
    """, users)

    conn.commit()

    print("=" * 50)
    print("DATABASE CREATED SUCCESSFULLY")
    print("=" * 50)
    print(f"Database Name : {DATABASE_NAME}")
    print(f"Table         : users")
    print(f"Records Added : {len(users)}")
    print("=" * 50)

    print("\nSample Login Credentials\n")

    for user in users:
        print(f"Username : {user[0]}")
        print(f"Password : {user[1]}")
        print("-" * 30)

    conn.close()

    print("\nDatabase setup completed successfully.")


if __name__ == "__main__":
    create_database()