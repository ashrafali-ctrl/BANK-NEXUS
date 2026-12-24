from manager_operations import ManagerOperations
from transaction_management import TransactionManagement
from security_management import SecurityManagement
from manager_management import ManagerManagement

class ManagerMenu:
    def __init__(self, database, hashing):
        self.database = database
        self.hashing=hashing
        self.run()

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

            if choice == "1":
                ManagerOperations(self.database,self.hashing)

            elif choice == "2":
                TransactionManagement(self.database)

            elif choice == "3":
                SecurityManagement(self.database, self.hashing)

            elif choice == "4":
                ManagerManagement(self.database, self.hashing)

            elif choice == "5":
                print("Manager logged out successfully.")
                input('press ENTER to continue ...')
                return

            else:
                print("!----- INVALID CHOICE -----!")
