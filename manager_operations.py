    # Close the selected account.
"""Interactive manager tools for customer and account administration."""
import getpass
import random
import os
from transaction_management import TransactionManagement


class ManagerOperations:
    # Set up manager operations and start the menu.
    def __init__(self, database, hashing):
        self.database = database
        self.hashing = hashing
        self.run()

    # Display and handle manager operation options.
    def run(self):
        actions = {
            "1": self.view_customers,
            "2": self.search_customer,
            "3": self.view_accounts,
            "4": self.create_additional_account,
            "5": self.manage_account_status,
            "6": self.close_account,
        }
        while True:
            print("\n" + "=" * 40)
            print("MANAGER OPERATIONS")
            print("=" * 40)
            for number, label in (("1", "View all customers"), ("2", "Search customer"),
                                  ("3", "View all accounts"), ("4", "Create additional account"),
                                  ("5", "Manage account status"), ("6", "Close account"),
                                   ("7", "Exit")):
                print(f"{number}. {label}")
            print("=" * 40)
            choice = input("Select an option (only with NUMBERS) => ").strip()
            os.system('cls')
            if choice in ('7','exit'):
                return
            action = actions.get(choice)
            if action:
                action()
            else:
                print("!----- INVALID CHOICE -----!")

    
    # Display customer records.
    def view_customers(self):
        customers = self.database.fetch_all_records("customers")

        if customers is False:
            return

        if not customers:
            print("No customers registered.")
            return

        print("=" * 107)
        print(f"| {'CUSTOMER ID':<13}{'NAME':<20}{'FATHER NAME':<20}{'DOB':<13}{'PHONE':<15}{'ADDRESS':<24}|")
        print("=" * 107)

        for customer in customers:
            print(f"| {customer['customer_id']:<13}{customer['customer_name']:<20}{customer['father_name']:<20}{str(customer['date_of_birth']):<13}{customer['phone_number']:<15}{customer['address']:<24}|")

        print("=" * 107)
        input("Press ENTER to continue...")
        os.system('cls')


    # Find and display a customer by ID.
    def search_customer(self):
        customer_id = input("Enter customer ID => ").strip().upper()
        customer = self.database.fetch_single_record("customers", "customer_id", customer_id)
        if customer is False:
            return
        if customer is None:
            print("!----- CUSTOMER NOT FOUND -----!")
            input('=> press ENTER to continue ...')
            return
        for key, value in customer.items():
            print('-' * 10,"Customer Info",'-'*10)
            print(f"| {key.replace('_', ' ').title():<20}: {value}|")
        accounts = self.database.fetch_customer_accounts(customer_id)
        if accounts is not False:
            print('-' * 10,"Accounts",'-'*10)
            self._print_accounts(accounts)
        input('=> press ENTER to continue ...')
        os.system('cls')

   
    # Display account records.
    def view_accounts(self):
        accounts = self.database.fetch_all_records("accounts")

        if accounts is False:
            return

        if not accounts:
            print("No accounts found.")
            return

        print("=" * 81)
        print(f"| {'ACCOUNT ID':<15}{'CUSTOMER ID':<15}{'TYPE':<15}{'BALANCE':<15}{'STATUS':<15}|")
        print("=" * 81)

        for account in accounts:
            print(f"| {account['account_id']:<15}{account['customer_id']:<15}{account['account_type']:<15}{account['balance']:<15}{account['account_status']:<15}|")

        print("=" * 81)
        input("Press ENTER to continue...")
        os.system('cls')



    # Print account records in a readable format.
    @staticmethod
    def _print_accounts(accounts):
        if not accounts:
            print("No accounts found.")
            input('=> press ENTER to continue ...')
            os.system('cls')
            return
        for account in accounts:
            print("-" * 60)
            for key, value in account.items():
                if key != "pin_hash":
                    print(f"| {key.replace('_', ' ').title():<20}: {value}|")
    

    # Collect details and create another customer account.
    def create_additional_account(self):
        customer_id = input("Existing customer ID => ").strip().upper()
        customer = self.database.fetch_single_record("customers", "customer_id", customer_id)
        if customer is False:
            return
        if customer is None:
            print("!----- CUSTOMER NOT FOUND -----!")
            input('press ENTER to continue ...')
            os.system('cls')
            return
        account_type = input("Account type (SAVINGS/CURRENT) => ").strip().upper()
        if account_type not in {"SAVINGS", "CURRENT"}:
            print("!----- INVALID ACCOUNT TYPE -----!")
            input('press ENTER to continue ...')
            os.system('cls')
            return
        while True:
            opening_balance = input("Initial deposit (minimum Rs. 1/-) => ").strip()
            if opening_balance.isdigit() and int(opening_balance) > 0:
                break
            print("!----- ENTER A VALID POSITIVE AMOUNT -----!")
        account_id = str(random.randint(1000000000, 9999999999))
        while True:
            existing = self.database.fetch_single_record("accounts", "account_id", account_id)
            if existing is False:
                return
            if existing is None:
                break
            account_id = str(random.randint(1000000000, 9999999999))
        while True:
            pin = getpass.getpass("Create a 4-digit PIN for this account => ").strip()
            if not pin.isdigit() or len(pin) != 4:
                print("!----- PIN MUST CONTAIN EXACTLY 4 DIGITS -----!")
                continue
            if getpass.getpass("Confirm PIN => ").strip() != pin:
                print("!----- PIN MIS-MATCHED; PLEASE TRY AGAIN -----!")
                continue
            break

        pin_hash = self.hashing.hash_pin(pin)
        input('=> press ENTER to create account ...')
        if self.database.create_additional_account(account_id, customer_id, account_type, pin_hash, int(opening_balance)):
            print(f"Account created successfully. Account ID: {account_id}")
            # Append the new account details to the local customer file.
            def details_into_file(customer_id, account_id, pin):
                    with open("customers_info.txt", "a", encoding="utf-8") as customers_info:
                        customers_info.write(str([[customer_id, account_id, pin]]) + "\n")
            details_into_file(customer_id,account_id,pin)
            
        else:
            print("!----- FAILED TO CREATE ACCOUNT -----!")
        input('=> press ENTER to continue ...')
        os.system('cls')

    
    # Change an account status after selecting an option.
    def manage_account_status(self):
        account_id = input("Account ID => ").strip()
        account = self.database.fetch_single_record("accounts", "account_id", account_id)
        if account is False:
            return
        if account is None:
            print("!----- ACCOUNT NOT FOUND -----!")
            input('=> press ENTER to continue ...')
            os.system('cls')
            return
        if account["account_status"] == "CLOSED":
            print("!----- CLOSED ACCOUNTS CANNOT BE REACTIVATED -----!")
            input('=> press ENTER to continue ...')
            os.system('cls')
            return
        print(f"Current status: {account['account_status']}")
        status = input("Update status (ACTIVE/FROZEN) => ").strip().upper()
        if status not in {"ACTIVE", "FROZEN"}:
            print("!----- INVALID STATUS -----!")
            input('=> press ENTER to continue ...')
            os.system('cls')
            return
        if self.database.update_account_status(account_id, status):
            print(f"Account status changed to {status}.")
        else:
            print("!----- FAILED TO UPDATE ACCOUNT STATUS -----!")
        input('=> press ENTER to continue ...')
        os.system('cls')

    # Close the selected account.
    def close_account(self):
        account_id = input("Account ID to close => ").strip()
     #   customer_id = input("Customer ID for verification => ").strip().upper()
        account = self.database.fetch_single_record("accounts", "account_id", account_id)
        if account is False:
            input('=> press ENTER to continue ...')
            return
        if account is None:
            print("!----- ACCOUNT NOT FOUND  -----!")
            input('=> press ENTER to continue ...')
            os.system('cls')
            return
        if account["account_status"] == "CLOSED":
            print("Account is already closed.")
            input('=> press ENTER to continue ...')
            os.system('cls')
            return
        if account["balance"] != 0:
            print("Account must have a zero balance before it can be closed.")
            input('=> press ENTER to continue ...')
            os.system('cls')
            return
        if input(f"Type CLOSE {account_id} to confirm => ").strip() != f"CLOSE {account_id}":
            print("Account closure cancelled.")
            input('=> press ENTER to continue ...')
            os.system('cls')
            return
        if self.database.update_account_status(account_id, "CLOSED"):
            print("Account closed successfully; transaction history is retained.")
        else:
            print("!----- FAILED TO CLOSE ACCOUNT -----!")
        input('=> press ENTER to continue ...')
        os.system('cls')