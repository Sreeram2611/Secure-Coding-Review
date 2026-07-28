"""
-------------------------------------------------------
Secure Coding Review Project
File: vulnerable_login.py

Purpose:
Intentionally vulnerable login application for
educational secure coding review.

WARNING:
This code is intentionally insecure.
DO NOT use in production.

Vulnerabilities Included:
1. SQL Injection
2. Plain-text Password Storage
3. Information Disclosure
4. Missing Input Validation
5. Poor Exception Handling
6. Unlimited Login Attempts
-------------------------------------------------------
"""

import sqlite3

DATABASE = "users_vulnerable.db"


def login():
    print("=" * 55)
    print("      VULNERABLE LOGIN APPLICATION")
    print("=" * 55)

    username = input("Username : ")
    password = input("Password : ")

    try:
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()

        # -------------------------------------------------
        # VULNERABILITY 1:
        # SQL Injection
        #
        # User input is directly concatenated into the query.
        # -------------------------------------------------

        query = (
            "SELECT * FROM users "
            "WHERE username = '" + username +
            "' AND password = '" + password + "'"
        )

        print("\n[DEBUG] Executing Query:")
        print(query)

        cursor.execute(query)

        user = cursor.fetchone()

        if user:
            print("\nLogin Successful!")
            print("-" * 40)
            print("User ID   :", user[0])
            print("Username  :", user[1])
            print("Password  :", user[2])      # Information disclosure
            print("Full Name :", user[3])
            print("Email     :", user[4])
            print("-" * 40)
        else:
            print("\nInvalid Username or Password.")

        conn.close()

    except Exception as e:

        # ---------------------------------------------
        # VULNERABILITY 2:
        # Reveals internal error information.
        # ---------------------------------------------

        print("\nDatabase Error:")
        print(e)


def main():

    while True:

        print("\n")
        print("=" * 55)
        print("1. Login")
        print("2. Exit")
        print("=" * 55)

        choice = input("Enter your choice: ")

        if choice == "1":
            login()

        elif choice == "2":
            print("\nGoodbye.")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()