"""
-------------------------------------------------------
Secure Coding Review Project
File: create_secure_database.py

Purpose:
Creates a secure SQLite database with passwords
hashed using bcrypt.

This file demonstrates secure password storage
as part of the remediation process.

-------------------------------------------------------
"""

import sqlite3
import bcrypt
import os

DATABASE_NAME = "users_secure.db"


def hash_password(password):
    """
    Returns a bcrypt hash of the given password.
    """
    salt = bcrypt.gensalt(rounds=12)
    return bcrypt.hashpw(password.encode(), salt).decode()


def create_database():

    # Delete old database if it exists
    if os.path.exists(DATABASE_NAME):
        os.remove(DATABASE_NAME)
        print("[INFO] Existing secure database removed.")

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
        (
            "admin",
            hash_password("admin123"),
            "System Administrator",
            "admin@example.com"
        ),
        (
            "john",
            hash_password("john123"),
            "John Smith",
            "john@example.com"
        ),
        (
            "alice",
            hash_password("alice123"),
            "Alice Johnson",
            "alice@example.com"
        ),
        (
            "sreeram",
            hash_password("sree123"),
            "Sreeram S P",
            "sreeram@example.com"
        )
    ]

    cursor.executemany("""
        INSERT INTO users (
            username,
            password,
            full_name,
            email
        )
        VALUES (?, ?, ?, ?)
    """, users)

    conn.commit()

    print("=" * 60)
    print("SECURE DATABASE CREATED SUCCESSFULLY")
    print("=" * 60)
    print(f"Database Name : {DATABASE_NAME}")
    print(f"Records Added : {len(users)}")
    print("=" * 60)

    print("\nStored Users\n")

    for user in users:
        print(f"Username : {user[0]}")
        print(f"Hash     : {user[1][:35]}...")
        print("-" * 50)

    conn.close()

    print("\nPasswords have been securely hashed using bcrypt.")
    print("Database setup completed successfully.")


if __name__ == "__main__":
    create_database()