#DATA BASE OPERATIONS
import os
import pg8000.dbapi
from dotenv import load_dotenv
from datetime import datetime

class DatabaseOperations:
    # Initialize the database connection state.
    def __init__(self):
        load_dotenv()
        self.__connection = None
        self.__cursor = None
    
    # Open a connection to the database.
    def __connect_database(self):

        try:
            self.__connection = pg8000.dbapi.connect(
                host=os.getenv("DB_HOST"),
                database=os.getenv("DB_NAME"),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD"),
                port=os.getenv("DB_PORT")
            )
            self.__cursor = self.__connection.cursor()
            return True
        except pg8000.dbapi.Error as error:
            print(f"Database connection failed, due to {error}")
            return False
        except Exception as error:
            print(f"UNEXPECTED ERROR : {error}")
            return False
    # Connect to the database and report the result.
    def check_connection(self):
        return self.__connect_database()

    # Check whether a database connection is ready.
    def __connection_check(self):
        if self.__connection is None or self.__cursor is None:
            print("Database connection is not available.")
            return False
        return True

    # Load column names for a single database record.
    def column_for_singlerecord(self,record):
         self.__for_singlerecord(record)

    # Convert the fetched database row into a dictionary.
    def __for_singlerecord(self):
        data = self.__cursor.fetchone()

        if data is None:
            return None

        columns = [column[0] for column in self.__cursor.description]

        return dict(zip(columns, data))

    # Reset a customer account PIN hash.
    def reset_customer_pin(self, account_id, pin_hash):
        return self.__changing_customer_pin(account_id, pin_hash)
    
    #creating new manager and id, pin
    def create_manager(self, managerid, manager_name, phone_number, pin_hash):
        return self.__create_new_manager(managerid, manager_name, phone_number, pin_hash)
    
    # Fetch statement transactions for an account.
    def bank_statement(self,account_id):
        return self.__fetching_statements(account_id)
    
    # Transfer an amount between two accounts.
    def transferring_amount(self, from_accout_id, to_account_id, amount, transaction_type):
        return self.__money_transfer(from_accout_id,to_account_id, amount, transaction_type)
    
    # Save a transaction record.
    def update_transactions(self,from_account_id,to_account_id,transaction_type,amount,transaction_date,commit=True):
        return self.__load_transactions(from_account_id,to_account_id,transaction_type,amount,transaction_date,commit)
    
    # Fetch one matching record from a database table.
    def fetch_single_record(self, table, column, value):
        if not self.__connection_check():
            return False
        data = None
        try:
            self.__cursor.execute(f"""
                    SELECT * from {table}
                    WHERE {column} = %s;""", (value,))
            data = self.__for_singlerecord()
        except pg8000.dbapi.Error as error:
            print(f"Database operations failed, due to {error}")
            return False
        except Exception as error:
            print(f"UNEXPECTED ERROR : {error}")
            return False
        else:
            return data

    # Fetch all records from a supported table.
    def fetch_all_records(self, table):
        """Return every row from one of the application's known tables."""
        allowed_tables = {"customers", "accounts"}
        if table not in allowed_tables or not self.__connection_check():
            return False
        try:
            self.__cursor.execute(f"SELECT * FROM {table} ORDER BY 1;")
            columns = [column[0] for column in self.__cursor.description]
            return [dict(zip(columns, row)) for row in self.__cursor.fetchall()]
        except pg8000.dbapi.Error as error:
            print(f"Database operations failed, due to {error}")
            return False
        except Exception as error:
            print(f"UNEXPECTED ERROR : {error}")
            return False

    # Fetch all accounts belonging to a customer.
    def fetch_customer_accounts(self, customer_id):
        if not self.__connection_check():
            return False
        try:
            self.__cursor.execute("""
                SELECT account_id, customer_id, account_type, balance, account_status
                FROM accounts WHERE customer_id = %s ORDER BY account_id;
            """, (customer_id,))
            columns = [column[0] for column in self.__cursor.description]
            return [dict(zip(columns, row)) for row in self.__cursor.fetchall()]
        except pg8000.dbapi.Error as error:
            print(f"Database operations failed, due to {error}")
            return False

    # Fetch accounts with the requested status.
    def fetch_accounts_by_status(self, status):
        if status not in {"ACTIVE", "FROZEN", "CLOSED"} or not self.__connection_check():
            return False
        try:
            self.__cursor.execute("""
                SELECT account_id, customer_id, account_type, account_status
                FROM accounts WHERE account_status = %s ORDER BY account_id;
            """, (status,))
            columns = [column[0] for column in self.__cursor.description]
            return [dict(zip(columns, row)) for row in self.__cursor.fetchall()]
        except pg8000.dbapi.Error as error:
            print(f"Database operations failed, due to {error}")
            return False
        except Exception as error:
            print(f"UNEXPECTED ERROR : {error}")
            return False
    
    # Save a new PIN hash for an eligible account.
    def __changing_customer_pin(self, account_id, pin_hash):
        """Replace a PIN hash only when the account is not closed."""
        if not self.__connection_check():
            return False
        try:
            self.__cursor.execute("""
                UPDATE accounts SET pin_hash = %s
                WHERE account_id = %s AND account_status <> 'CLOSED';
            """, (pin_hash, account_id))
            if self.__cursor.rowcount != 1:
                self.__connection.rollback()
                return False
            self.__connection.commit()
            return True
        except pg8000.dbapi.Error as error:
            print(f"Database operations failed, due to {error}")
            self.__connection.rollback()
            return False
        except Exception as error:
            print(f"UNEXPECTED ERROR : {error}")
            self.__connection.rollback()
            return False
    
    # Save a new manager and their PIN hash.
    def __create_new_manager(self, manager_id, manager_name, phone_number, pin_hash):
        if not self.__connection_check():
            return False
        try:
            self.__cursor.execute("""
                INSERT INTO managers (manager_id, manager_name, phone_number, pin_hash)
                VALUES (%s, %s, %s, %s);
            """, (manager_id, manager_name, phone_number, pin_hash))
            self.__connection.commit()
            return True
        except pg8000.dbapi.Error as error:
            print(f"Database operations failed, due to {error}")
            self.__connection.rollback()
            return False
        except Exception as error:
            print(f"UNEXPECTED ERROR : {error}")
            self.__connection.rollback()
            return False

    # Fetch all manager records.
    def fetch_all_managers(self):
        if not self.__connection_check():
            return False
        try:
            self.__cursor.execute("""
                SELECT manager_id, manager_name, phone_number
                FROM managers ORDER BY manager_id;
            """)
            columns = [column[0] for column in self.__cursor.description]
            return [dict(zip(columns, row)) for row in self.__cursor.fetchall()]
        except pg8000.dbapi.Error as error:
            print(f"Database operations failed, due to {error}")
            return False
        except Exception as error:
            print(f"UNEXPECTED ERROR : {error}")
            return False

    # Create another account for an existing customer.
    def create_additional_account(self, account_id, customer_id, account_type, pin_hash, balance):
        if not self.__connection_check():
            return False
        try:
            self.__cursor.execute("""
                INSERT INTO accounts (account_id, customer_id, account_type, pin_hash, balance, account_status)
                VALUES (%s, %s, %s, %s, %s, 'ACTIVE');
            """, (account_id, customer_id, account_type, pin_hash, balance))
            self.__connection.commit()
            return True
        except pg8000.dbapi.Error as error:
            print(f"Database operations failed, due to {error}")
            self.__connection.rollback()
            return False
        except Exception as error:
            print(f"UNEXPECTED ERROR : {error}")
            self.__connection.rollback()
            return False

    # Change the status of an account.
    def update_account_status(self, account_id, status):
        if status not in {"ACTIVE", "FROZEN", "CLOSED"} or not self.__connection_check():
            return False
        try:
            self.__cursor.execute("""
                UPDATE accounts SET account_status = %s
                WHERE account_id = %s AND account_status <> 'CLOSED';
            """, (status, account_id))
            if self.__cursor.rowcount != 1:
                self.__connection.rollback()
                return False
            self.__connection.commit()
            return True
        except pg8000.dbapi.Error as error:
            print(f"Database operations failed, due to {error}")
            self.__connection.rollback()
            return False
        except Exception as error:
            print(f"UNEXPECTED ERROR : {error}")
            self.__connection.rollback()
            return False

    # Save the customer and account details.
    def inserting_customer_details(self,account):
        if not self.__connection_check():
            return False

        try:
            self.__cursor.execute("""
                    INSERT INTO customers (
                    customer_id, 
                    customer_name,
                    father_name,
                    date_of_birth,
                    phone_number,
                    address,
                    created_at)
                    values (%s,%s,%s,%s,%s,%s,%s);
                    """, (account.customer_id, account.cname, account.fname, account.date_of_birth,
                        account.phone_number, account.address, account.created_at))

            self.__cursor.execute("""
                    INSERT INTO accounts (
                                account_id,
                                customer_id,
                                account_type,
                                pin_hash,
                                balance,
                                account_status)
                                values (%s,%s,%s,%s,%s,%s);
                                """, (account.account_id, account.customer_id, account.account_type,
                                    account._coded_pin, account.amount, account.account_status))
            self.__connection.commit()
            return True
        except pg8000.dbapi.Error as error:
            print(f"Database operations failed, due to {error}")
            if self.__connection is not None:
                self.__connection.rollback()
            return False
        except Exception as error:
            print(f"UNEXPECTED ERROR : {error}")
            if self.__connection is not None:
                self.__connection.rollback()
            return False
    
    # Fetch transactions matching the supplied filters.
    def fetch_transactions(self, transaction_id=None, account_id=None, transaction_type=None):

        if not self.__connection_check():
            return False

        try:
            if transaction_id is not None:
                self.__cursor.execute(
                    "SELECT * FROM transactions WHERE transaction_id = %s",
                    (transaction_id,)
                )

            elif account_id is not None:
                self.__cursor.execute(
                    """SELECT * FROM transactions
                    WHERE from_account_id = %s OR to_account_id = %s
                    ORDER BY transaction_date DESC""",
                    (account_id, account_id)
                )

            elif transaction_type is not None:
                self.__cursor.execute(
                    "SELECT * FROM transactions WHERE transaction_type = %s",
                    (transaction_type,)
                )

            else:
                self.__cursor.execute(
                    """SELECT * FROM transactions
                    ORDER BY transaction_date DESC"""
                )

            columns = [column[0] for column in self.__cursor.description]

            return [
                dict(zip(columns, row))
                for row in self.__cursor.fetchall()
            ]

        except pg8000.dbapi.Error as error:
            print(f"Database operations failed: {error}")
            return False
        except Exception as error:
            print(f"UNEXPECTED ERROR : {error}")
            return False


    # Retrieve statement transaction records for an account.
    def __fetching_statements(self,account_id):
        if not self.__connection_check():
            return False

        data = None
        try:
                    self.__cursor.execute(f"""
                           SELECT *
                            FROM transactions
                            WHERE from_account_id = %s
                                OR to_account_id = %s
                            ORDER BY transaction_date DESC;""", (account_id,account_id))
                    data = self.__cursor.fetchall()
                    columns = [column[0] for column in self.__cursor.description]
                    data = [dict(zip(columns, record)) for record in data]
        except pg8000.dbapi.Error as error:
                    print(f"Database operations failed, due to {error}")
                    return False
        except Exception as error:
                    print(f"UNEXPECTED ERROR : {error}")
                    return False
        else:
                    return data
    
    # Update both account balances for a transfer.
    def __money_transfer(self, from_account_id, to_account_id, amount, transaction_type):
        """Update sender and recipient balances atomically."""
        if not self.__connection_check():
            return False

        try:
            self.__cursor.execute("""
                    UPDATE accounts
                    SET balance = balance - %s
                    WHERE account_id = %s;
                    """, (amount, from_account_id))
            if self.__cursor.rowcount != 1:
                self.__connection.rollback()
                return False

            self.__cursor.execute("""
                    UPDATE accounts
                    SET balance = balance + %s
                    WHERE account_id = %s;
                    """, (amount, to_account_id))
            if self.__cursor.rowcount != 1:
                            self.__connection.rollback()
                            return False
            self.updated_at= datetime.now()
            if not self.update_transactions(from_account_id,to_account_id,transaction_type,amount,self.updated_at,commit=False):
                self.__connection.rollback()
                return False
           

            self.__connection.commit()
            return True
        except pg8000.dbapi.Error as error:
            print(f"Database operations failed, due to {error}")
            if self.__connection is not None:
                self.__connection.rollback()
            return False
        except Exception as error:
            print(f"UNEXPECTED ERROR : {error}")
            if self.__connection is not None:
                self.__connection.rollback()
            return False
    
    # Update a matching record in a database table.
    def updating_record(self, table, set_column, set_value, where_column, where_value):
        if not self.__connection_check():
            return False

        try:
            self.__cursor.execute(f"""
                    UPDATE {table}
                    SET {set_column} = %s
                    WHERE {where_column} = %s;""", (set_value, where_value))
            if self.__cursor.rowcount == 0:
                self.__connection.rollback()
                print("No records were affected by the update.")
                return False
            self.__connection.commit()
            print("!----- Record updated successfully -----!")
            return True
        except pg8000.dbapi.Error as error:
            print(f"Database operations failed, due to {error}")
            if self.__connection is not None:
                self.__connection.rollback()
            return False
        except Exception as error:
            print(f"UNEXPECTED ERROR : {error}")
            if self.__connection is not None:
                self.__connection.rollback()
            return False
    
    # Insert transaction details into the database.
    def __load_transactions(self,from_account_id,to_account_id,transaction_type,amount,transaction_date,commit=True):
        if not self.__connection_check():
                return False
        try:
            self.__cursor.execute(f"""
                        INSERT INTO transactions (
                        from_account_id,
                        to_account_id,
                        transaction_type,
                        amount,
                        transaction_date)
                        VALUES (%s, %s, %s, %s, %s);""",(from_account_id,to_account_id,transaction_type,amount,transaction_date))
            if commit:
                self.__connection.commit()
            return True
        except pg8000.dbapi.Error as error:
            print(f"Database operations failed, due to {error}")
            if self.__connection is not None:
                self.__connection.rollback()
                return False
        except Exception as error:
            print(f"UNEXPECTED ERROR : {error}")
            if self.__connection is not None:
                self.__connection.rollback()
                return False    
    
    # Close the database cursor and connection.
    def close(self):
        cursor = self.__cursor
        connection = self.__connection
        self.__cursor = None
        self.__connection = None

        try:
            if cursor is not None:
                cursor.close()
        finally:
            if connection is not None:
                connection.close()
