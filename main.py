#main program file
import os
import getpass
from creating_account import CreateAccount
from customer import CustomerOperations
from pin_security import PasswordCoding
from database_operations import DatabaseOperations
from manager_menu import ManagerMenu


# Verify a manager login and open manager operations.
def manager_login(database, hashing):
    manager_id = input("Manager ID => ").strip().upper()
    manager = database.fetch_single_record("managers", "manager_id", manager_id)
    if manager is False:
        return False
    if manager is None:
        print("!----- MANAGER DATA NOT FOUND -----!")
        input("press ENTER to continue ...")
        return False

    attempts = 3
    while attempts > 0:
        pin = getpass.getpass("Manager PIN => ").strip()
        if not pin.isdigit() or len(pin) != 4:
            attempts -= 1
            print(f"!----- INVALID PIN; {attempts} ATTEMPTS REMAINING -----!")
            continue

        verification = hashing.verify_pin(pin, manager["pin_hash"])
        if verification:
            print("Manager authenticated successfully.")
            input('press ENTER to continue ...')
            return True
        if verification is None:
            return False

        attempts -= 1
        print(f"!----- INCORRECT PIN; {attempts} ATTEMPTS REMAINING -----!")

    print("!----- MAXIMUM LOGIN ATTEMPTS REACHED -----!")
    input('press ENTER to continue ...')
    return False

database = DatabaseOperations()
try:
    connection_status=database.check_connection()
    if not connection_status:
        print("!----- SORRY, FAILED TO CONNECT WITH DATABASE -----!")
        raise SystemExit
    hashing = PasswordCoding(database)

    while True:
        print("\n" + "*" * 35)
        print(" " * 12, "BANKNEXUS")
        print("*" * 35)
        print("1. Create Account")
        print("2. Customer Operations")
        print("3. Manager")
        print("4. Exit")
        print("-" * 35)

        choice = input("Select an option (1-4) => ").strip().upper()

        if choice in ('1', 'CREATE ACCOUNT','CA'):
            account = CreateAccount(database, hashing)
            if account.creating_status is not False:
                if database.inserting_customer_details(account):
                    print("*----- DATA STORED SUCCESSFULLY -----*")
                    input('press ENTER to continue ...')
                    os.system('cls')
                else:
                    print("!----- FAILED TO STORE DATA -----!")
            else:
                print('!----- ACCOUNT CREATION FAILS -----!')

        elif choice in ('2', 'CUSTOMER OPERATIONS', 'CO'):
            CustomerOperations(database, hashing)

        elif choice in ('3', 'MANAGER', 'MO'):
            if manager_login(database, hashing):
                ManagerMenu(database, hashing)
        
        elif choice in ('4', 'EXIT'):
            print("&----- Thank you for using BankNexus Application -----&")
            break
        
        else:
            print("!----- INVALID CHOICE! Please enter 1, 2, 3, or 4 -----!")
finally:
    database.close()
