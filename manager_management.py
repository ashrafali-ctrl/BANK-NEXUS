"""Manager account creation and listing tools."""
import getpass
import os

class ManagerManagement:
    # Set up manager management and start its menu.
    def __init__(self, database, hashing):
        self.database = database
        self.hashing = hashing
        self.run()

    # Display and handle manager management options.
    def run(self):
        actions = {
            "1": self.create_manager,
            "2": self.view_all_managers,
        }
        while True:
            print("\n" + "=" * 40)
            print("MANAGER MANAGEMENT")
            print("=" * 40)
            print("1. Create New Manager")
            print("2. View All Managers")
            print("3. Return to Manager Menu")
            print("=" * 40)
            choice = input("Select an option (only with numbers) => ").strip()
            if choice in ('3','exit'):
                return
            action = actions.get(choice)
            if action:
                action()
            else:
                print("!----- INVALID CHOICE -----!")

    # Collect details and create a manager account.
    def create_manager(self):
        manager_id = input("Manager ID (5 characters) => ").strip().upper()
        if len(manager_id) != 5:
            print("!----- MANAGER ID MUST CONTAIN 5 CHARACTERS -----!")
            return

        manager_name = input("Manager name => ").strip()
        phone_number = input("Phone number => ").strip()
        if not manager_name or not phone_number:
            print("!----- NAME AND PHONE NUMBER ARE REQUIRED -----!")
            return

        while True:
            pin = getpass.getpass("Create a 4-digit manager PIN => ").strip()
            if not pin.isdigit() or len(pin) != 4:
                print("!----- PIN MUST CONTAIN EXACTLY 4 DIGITS -----!")
                continue
            confirmation = getpass.getpass("Confirm PIN => ").strip()
            if pin != confirmation:
                print("!----- PIN MIS-MATCHED; PLEASE TRY AGAIN -----!")
                continue
            break

        pin_hash = self.hashing.hash_pin(pin)
        if self.database.create_manager(manager_id, manager_name, phone_number, pin_hash):
            print("Manager created successfully.")
            # Append the manager details to the local manager file.
            def details_into_file(manager_id,manager_name,pin):
                    with open("managers_info.txt", "a", encoding="utf-8") as managers_info:
                        managers_info.write(str([[manager_id, manager_name, pin]]) + "\n")
            details_into_file(manager_id,manager_name,pin)
        else:
            print("!----- FAILED TO CREATE MANAGER; CHECK MANAGER ID AND PHONE NUMBER -----!")
        input("Press ENTER to continue...")
        os.system('cls')

    # Display the manager records from the database.
    def view_all_managers(self):
        managers = self.database.fetch_all_managers()
        if managers is False:
            return
        if not managers:
            print("No managers found.")
            input("Press ENTER to continue...")
            return

        print("=" * 75)
        print(f"| {'MANAGER ID':<15}{'MANAGER NAME':<30}{'PHONE NUMBER':<25}|")
        print("=" * 75)
        for manager in managers:
            print(f"| {manager['manager_id']:<15}{manager['manager_name']:<30}{manager['phone_number']:<25}|")
        print("=" * 75)
        input("Press ENTER to continue...")
        os.system('cls')
