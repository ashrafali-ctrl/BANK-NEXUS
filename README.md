# BankNexus – Banking Management System

A Python-based command-line banking management application built using Object-Oriented Programming (OOP), PostgreSQL, and secure authentication.

BankNexus brings essential banking operations together in a single application, providing separate functionalities for customers and managers.

The project evolved from a basic ATM application into a banking management system with account management, transaction processing, security, and database integration.

---

## Features

### 1. Customer Operations
- Create a new bank account.
- Authenticate using a secure PIN.
- Check account balance.
- Deposit and withdraw money.
- Transfer money between accounts.
- View account transaction statements.
- Change account PIN.
- Access customer-owned accounts.

### 2. Manager Operations
- Create and view manager accounts.
- View and search customer records.
- View customer account details.
- Create additional accounts for existing customers.
- Manage account status (ACTIVE, FROZEN, CLOSED).
- Reset customer PINs.
- Review frozen and closed accounts.
- Manage customer account access.

### 3. Security
- Argon2-based PIN hashing.
- Environment variables for database credentials.
- Separate customer and manager operations.
- Account ownership verification.
- Account status validation.
- Restricted access to sensitive operations.

### 4. Transaction Management
- Deposit transactions.
- Withdrawal transactions.
- Account-to-account transfers.
- Transaction history storage.
- Bank statement generation.
- Database transaction handling with commit and rollback.

---

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Database | PostgreSQL |
| Database Connectivity | pg8000 |
| Authentication Security | Argon2 |
| Environment Configuration | python-dotenv |
| Version Control | Git & GitHub |

### Concepts Applied
- Object-Oriented Programming
- Encapsulation
- Inheritance
- SQL and Relational Database Management
- Exception Handling
- Data Validation
- Database Transactions

---

## Project Structure

```text
BankNexus/
│
├── Application Entry Point
│   └── main.py
│       ├── creating_account.py
│       ├── customer.py
│       └── manager_menu.py
│
├── Customer Module
│   └── customer.py
│       ├── atm_operations.py
│       │   └── Deposit, Withdrawal & Balance
│       │
│       ├── transactions.py
│       │   └── Fund Transfers
│       │
│       └── bank_statement.py
│           └── Statement Generation
│
├── Manager Module
│   └── manager_menu.py
│       ├── manager_operations.py
│       │   └── Customer & Account Management
│       │
│       ├── transaction_management.py
│       │   └── Transaction History & Search
│       │
│       ├── security_management.py
│       │   └── PIN Reset & Account Status Review
│       │
│       └── manager_management.py
│           └── Manager Account Management
│
├── Shared Components
│   ├── database_operations.py
│   │   └── PostgreSQL Database Operations
│   │
│   └── pin_security.py
│       └── PIN Hashing & Verification
│
├── Configuration
│   ├── .env
│   └── .gitignore
│
└── README.md
```

### Module Overview

| Module | Responsibility |
|---|---|
| Application Entry Point | Initializes the application and handles main navigation |
| Customer Module | Handles customer banking operations |
| Manager Module | Provides administrative and management functionalities |
| Shared Components | Provides database and authentication functionality |
| Configuration | Manages environment settings and Git exclusions |

## Database Design

BankNexus uses PostgreSQL to store and manage banking information.

The main database tables include:

| Table | Purpose |
|---|---|
| customers | Stores customer information |
| accounts | Stores account details, PIN hashes, balances, and account status |
| managers | Stores manager credentials and information |
| transactions | Maintains transaction history |

The database uses relational constraints to maintain data integrity and relationships between records.

---

## Installation and Setup

### Prerequisites
- Python 3.x
- PostgreSQL
- Git

### 1. Clone the repository

```bash
git clone https://github.com/ashrafali-ctrl/BANK-NEXUS---using-OOP-.git
```

### 2. Navigate to the project directory

```bash
cd BANK-NEXUS---using-OOP-
```

### 3. Install dependencies

```bash
pip install pg8000 python-dotenv argon2-cffi
```

### 4. Configure PostgreSQL

Create a PostgreSQL database named `banknexus` and configure the required database tables.

### 5. Configure environment variables

Create a `.env` file in the project directory:

```env
DB_HOST=localhost
DB_NAME=banknexus
DB_USER=your_username
DB_PASSWORD=your_password
DB_PORT=5432
```

Replace the example values with your PostgreSQL credentials.

**Important:** Never upload your `.env` file or database credentials to GitHub.

### 6. Run the application

```bash
python main.py
```

---

## Current Project Scope

BankNexus currently operates as a command-line application (CLI).

The primary focus of this version is implementing customer operations, manager functionalities, database management, transaction processing, and security.

### Future Enhancements
- Web-based user interface.
- Cloud database integration.
- Further application improvements and testing.

---

## Developer

**Ashraf Ali**

GitHub: [ashrafali-ctrl](https://github.com/ashrafali-ctrl)

This project was developed as a practical learning project to strengthen knowledge of Python, Object-Oriented Programming, PostgreSQL, database management, and application security.

---

*BankNexus – Connecting Banking Operations Through Python.*
