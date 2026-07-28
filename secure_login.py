"""
-------------------------------------------------------
Secure Coding Review Project
File: secure_login.py

Purpose:
Secure login application implementing secure
coding best practices.

Security Improvements:
1. Parameterized SQL Queries
2. Password Hashing (bcrypt)
3. Input Validation
4. Generic Error Messages
5. Secure Exception Handling
6. Limited Login Attempts

-------------------------------------------------------
"""

import sqlite3
import bcrypt

DATABASE = "users_secure.db"
MAX_LOGIN_ATTEMPTS = 3


def validate_input(username, password):
    """
    Basic input validation.
    """

    if not username.strip():
        print("Username cannot be empty.")
        return False

    if not password.strip():
        print("Password cannot be empty.")
        return False

    if len(username) > 50:
        print("Username too long.")
        return False

    if len(password) > 128:
        print("Password too long.")
        return False

    return True


def authenticate(username, password):
    """
    Authenticates the user securely.
    """

    try:

        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()

        # --------------------------------------------
        # Secure Parameterized Query
        # --------------------------------------------

        cursor.execute(
            """
            SELECT username,
                   password,
                   full_name,
                   email
            FROM users
            WHERE username = ?
            """,
            (username,)
        )

        user = cursor.fetchone()

        conn.close()

        if user is None:
            return None

        stored_hash = user[1]

        # SQLite may return TEXT
        if isinstance(stored_hash, str):
            stored_hash = stored_hash.encode()

        if bcrypt.checkpw(password.encode(), stored_hash):

            return {
                "username": user[0],
                "fullname": user[2],
                "email": user[3]
            }

        return None

    except sqlite3.Error:

        # Don't expose internal database errors
        print("Authentication service unavailable.")
        return None


def login():

    print("=" * 60)
    print("         SECURE LOGIN APPLICATION")
    print("=" * 60)

    attempts = 0

    while attempts < MAX_LOGIN_ATTEMPTS:

        username = input("Username : ").strip()
        password = input("Password : ")

        if not validate_input(username, password):
            print()
            continue

        user = authenticate(username, password)

        if user:

            print("\nLogin Successful")
            print("-" * 40)
            print("Username :", user["username"])
            print("Name     :", user["fullname"])
            print("Email    :", user["email"])
            print("-" * 40)

            return

        attempts += 1

        remaining = MAX_LOGIN_ATTEMPTS - attempts

        if remaining > 0:

            print("\nInvalid username or password.")
            print(f"Remaining Attempts: {remaining}\n")

    print("\nMaximum login attempts exceeded.")
    print("Access temporarily denied.")


def main():

    while True:

        print("\n")
        print("=" * 60)
        print("1. Login")
        print("2. Exit")
        print("=" * 60)

        choice = input("Enter your choice: ").strip()

        if choice == "1":

            login()

        elif choice == "2":

            print("\nThank you.")

            break

        else:

            print("Invalid choice.")


if __name__ == "__main__":
    main()