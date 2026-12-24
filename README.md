# BankNexus – Banking Management System

**BankNexus** is a Python-based, command-line banking management application developed using Object-Oriented Programming (OOP). It brings essential banking operations together in one application, with separate interfaces for customers and managers.

The project started as a basic ATM application and gradually evolved into a banking management system with account management, transaction processing, authentication, and database integration.

## Features

### Customer Operations

- Create a new bank account.
- Secure customer authentication using PINs.
- Check account balance.
- Deposit and withdraw money.
- Transfer funds between accounts.
- View bank statements.
- Change account PIN.

### Manager Operations

- View and search customer records.
- View customer accounts.
- Create additional accounts for existing customers.
- Manage account status (Active/Frozen).
- Close accounts.
- Reset customer PINs.
- View frozen and closed accounts.
- Create and view manager accounts.

### Security

- Argon2 PIN hashing.
- Environment variables for database credentials.
- Separate customer and manager access.
- Account ownership and status verification.

## Technologies Used

- **Programming Language:** Python
- **Database:** PostgreSQL
- **Database Library:** pg8000
- **Security:** Argon2
- **Environment Management:** python-dotenv
- **Concepts:** Object-Oriented Programming, SQL, Database Relationships and Exception Handling.

## Project Scope

The current version of BankNexus is a command-line application (CLI). Its planned feature scope is implemented, with ongoing testing, bug fixes, and refinements.

A web-based interface is planned as a future development phase.

## Getting Started

### Prerequisites

- Python 3.x
- PostgreSQL
- Required Python packages

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/ashrafali-ctrl/BANK-NEXUS---using-OOP-.git
   ```

2. Navigate to the project directory:

   ```bash
   cd BANK-NEXUS---using-OOP-
   ```

3. Install the required packages:

   ```bash
   pip install pg8000 python-dotenv argon2-cffi
   ```

4. Configure your PostgreSQL database and create the required tables.

5. Create a `.env` file in the project directory with your database credentials:

   ```env
   DB_HOST=localhost
   DB_NAME=banknexus
   DB_USER=your_username
   DB_PASSWORD=your_password
   DB_PORT=5432
   ```

6. Run the application:

   ```bash
   python main.py
   ```

## Developer

Developed as a personal learning project to strengthen practical knowledge of Python, OOP, PostgreSQL, database management, and application security.

**GitHub:** [ashrafali-ctrl](https://github.com/ashrafali-ctrl)

---

*BankNexus – Connecting banking operations through Python.*
