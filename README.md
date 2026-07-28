# 🔐 Secure Coding Review

## 📌 Overview

The **Secure Coding Review** project was developed as part of the **CodeAlpha Cyber Security Internship**. It demonstrates how security vulnerabilities can be identified, analyzed, and remediated in a Python application.

The project contains two implementations of a simple login system:

* **Vulnerable Version** – Intentionally developed with common security flaws for educational purposes.
* **Secure Version** – Implements secure coding practices to mitigate the identified vulnerabilities.

The project also includes static code analysis using **Bandit**, database implementations for both versions, and a detailed security review report.

---

# 🎯 Objectives

* Perform a secure code review of a Python application.
* Identify common security vulnerabilities.
* Analyze the source code using manual inspection.
* Perform static analysis using Bandit.
* Implement secure coding best practices.
* Compare vulnerable and secure implementations.

---

# ✨ Features

* 🔍 Manual Secure Code Review
* 🛡 Static Code Analysis using Bandit
* 🗄 SQLite Database Integration
* 🔓 Vulnerable Login Application
* 🔐 Secure Login Application
* 🔑 bcrypt Password Hashing
* 🚫 SQL Injection Prevention
* ✅ Input Validation
* 🔒 Secure Error Handling
* 📊 Security Audit Report

---

# 🛠 Technologies Used

* Python 3
* SQLite3
* bcrypt
* Bandit
* Git & GitHub

---

# 📂 Project Structure

```text
Secure-Coding-Review/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── create_vulnerable_database.py
├── create_secure_database.py
│
├── vulnerable_login.py
├── secure_login.py
│
├── users_vulnerable.db
├── users_secure.db
│
├── bandit-report.txt
├── Secure_Coding_Review_Report.docx
├── Secure_Coding_Review_Report.pdf
│
└── screenshots/
```

---

# ⚙️ Installation

Clone the repository:

```bash
git clone [https://github.com/yourusername/Secure-Coding-Review.git](https://github.com/Sreeram2611/-Secure-Coding-Review-.git)
```

Move into the project directory:

```bash
cd Secure-Coding-Review
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Project

## Step 1 – Create the Vulnerable Database

```bash
python create_vulnerable_database.py
```

---

## Step 2 – Run the Vulnerable Login Application

```bash
python vulnerable_login.py
```

Sample credentials:

```text
Username : admin
Password : admin123
```

---

## Step 3 – Create the Secure Database

```bash
python create_secure_database.py
```

---

## Step 4 – Run the Secure Login Application

```bash
python secure_login.py
```

Sample credentials:

```text
Username : admin
Password : admin123
```

---

## Step 5 – Perform Static Analysis

```bash
python -m bandit vulnerable_login.py
```

To save the output:

```bash
python -m bandit vulnerable_login.py -f txt > bandit-report.txt
```

---

# 🔍 Vulnerabilities Identified

The vulnerable application intentionally contains the following security issues:

| Vulnerability               | Risk Level |
| --------------------------- | ---------- |
| SQL Injection               | High       |
| Plain-text Password Storage | High       |
| Information Disclosure      | Medium     |
| Missing Input Validation    | Medium     |
| Verbose Error Messages      | Medium     |
| Unlimited Login Attempts    | Low        |

---

# ✅ Security Improvements

The secure implementation includes:

* Parameterized SQL queries
* bcrypt password hashing
* Input validation
* Generic error messages
* Limited login attempts
* Improved authentication flow

---

# 📊 Vulnerable vs Secure Comparison

| Feature             | Vulnerable Version           | Secure Version        |
| ------------------- | ---------------------------- | --------------------- |
| SQL Queries         | Dynamic String Concatenation | Parameterized Queries |
| Password Storage    | Plain Text                   | bcrypt Hashed         |
| Input Validation    | No                           | Yes                   |
| Error Handling      | Detailed Errors              | Generic Messages      |
| Login Attempts      | Unlimited                    | Limited               |
| Password Disclosure | Yes                          | No                    |

---

# 📸 Screenshots

Create a `screenshots` folder and include images such as:

```text
screenshots/
│
├── vulnerable-db.png
├── vulnerable-login.png
├── bandit-analysis.png
├── secure-db.png
├── secure-login.png
```

---

# 📚 Learning Outcomes

This project demonstrates:

* Secure coding principles
* Authentication security
* Password hashing
* SQL Injection prevention
* Static Application Security Testing (SAST)
* Manual security auditing
* Risk assessment and remediation

---

# 📄 Documentation

The repository includes:

* Secure Coding Review Report (DOCX)
* Secure Coding Review Report (PDF)
* Bandit Static Analysis Report

---

# ⚠️ Disclaimer

This repository contains intentionally vulnerable code for **educational purposes only**. The vulnerable implementation is included to demonstrate common security issues and should **never be used in production**.

---

# 👨‍💻 Author

**Sreeram S P**

B.Tech Computer Science & Engineering (Cyber Security)

SRM Institute of Science and Technology, Tiruchirappalli

---

# 📄 License

This project was developed for the **CodeAlpha Cyber Security Internship** as part of the Secure Coding Review task.
