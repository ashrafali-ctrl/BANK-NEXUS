import os
from manager_operations import ManagerOperations
from transaction_management import TransactionManagement
from security_management import SecurityManagement
from manager_management import ManagerManagement

class ManagerMenu:
    # Set up the manager menu.
    def __init__(self, database, hashing):
        self.database = database
        self.hashing=hashing
        self.run()

    # Display and handle the manager menu options.
    def run(self):
        while True:
            print("\n" + "=" * 42)
            print("           BANKNEXUS - MANAGER")
            print("=" * 42)
            print("1. Customer Management & Account Management")
            print("2. Transaction Management")
            print("3. Security Management")
            print("4. Manager Management")
            print("5. Logout")
            print("=" * 42)

            choice = input("Select an option => ").strip()
            

            if choice in ('1', 'cm', 'am', 'customer management', 'account management'):
                ManagerOperations(self.database,self.hashing)

            elif choice in ('2', 'tm', 'transaction management'):
                TransactionManagement(self.database)

            elif choice in ('3', 'sm', 'security management'):
                SecurityManagement(self.database, self.hashing)

            elif choice in ('4', 'mm', 'manager management'):
                ManagerManagement(self.database, self.hashing)

            elif choice in ('5','exit'):
                print("Manager logged out successfully.")
                input('press ENTER to continue ...')
                os.system('cls')
                return

            else:
                print("!----- INVALID CHOICE -----!")
