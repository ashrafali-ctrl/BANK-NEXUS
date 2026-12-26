"""Manager tools for PIN resets and account status review."""
import getpass
import os

class SecurityManagement:
    # Set up security management and start its menu.
    def __init__(self, database, hashing):
        self.database = database
        self.hashing = hashing
        self.run()

    # Display and handle security management options.
    def run(self):
        actions = {
            "1": self.reset_customer_pin,
            "2": self.view_frozen_accounts,
            "3": self.view_closed_accounts,
        }
        while True:
            print("\n" + "=" * 42)
            print("           SECURITY MANAGEMENT")
            print("=" * 42)
            print("1. Reset Customer PIN")
            print("2. View Frozen Accounts")
            print("3. View Closed Accounts")
            print("4. Return to Manager Menu")
            print("=" * 42)
            choice = input("Select an option => ").strip()
            os.system('cls')
            if choice in ('4', 'exit'):
                return
            action = actions.get(choice)
            if action:
                action()
            else:
                print("!----- INVALID CHOICE -----!")

    # Display accounts that are frozen.
    def view_frozen_accounts(self):
        self.view_accounts("FROZEN")
    
    # Display accounts that are closed.
    def view_closed_accounts(self):
        self.view_accounts("CLOSED")
    
    # Collect details and reset a customer PIN.
    def reset_customer_pin(self):
        account_id = input("Customer Account ID => ").strip()
        account = self.database.fetch_single_record("accounts", "account_id", account_id)
        if account is False:
            return
        if account is None:
            print("!----- ACCOUNT NOT FOUND -----!")
            input('press ENTER to continue ...')
            return
        if account["account_status"] == "CLOSED":
            print("!----- CLOSED ACCOUNTS ARE NOT ELIGIBLE FOR A PIN RESET -----!")
            input('press ENTER to continue ...')
            return

        customer_id = input("Confirm Customer ID => ").strip().upper()
        if customer_id != str(account["customer_id"]).upper():
            print("!----- CUSTOMER VERIFICATION FAILED -----!")
            input('press ENTER to continue ...')
            return

        while True:
            new_pin = getpass.getpass("Enter new 4-digit PIN => ").strip()
            if not new_pin.isdigit() or len(new_pin) != 4:
                print("!----- PIN MUST CONTAIN EXACTLY 4 DIGITS -----!")
                continue
            confirmation = getpass.getpass("Confirm new PIN => ").strip()
            if new_pin != confirmation:
                print("!----- PIN MIS-MATCHED; PLEASE TRY AGAIN -----!")
                continue
            break

        pin_hash = self.hashing.hash_pin(new_pin)
        if self.database.reset_customer_pin(account_id, pin_hash):
            print("PIN reset successfully.")
        else:
            print("!----- PIN RESET FAILED; CHECK ACCOUNT STATUS AND TRY AGAIN -----!")
        input('press ENTER to continue ...')
        os.system('cls')

    # Display accounts with the requested status.
    def view_accounts(self, status):
        accounts = self.database.fetch_accounts_by_status(status)
        if accounts is False:
            return
        if not accounts:
            print(f"No {status.lower()} accounts found.")
            return

        print("=" * 70)
        print(f"| {'ACCOUNT ID':<16}{'CUSTOMER ID':<16}{'ACCOUNT TYPE':<18}{'STATUS':<14}   |")
        print("=" * 70)
        for account in accounts:
            print(f"| {account['account_id']:<16}{account['customer_id']:<16}{account['account_type']:<18}{account['account_status']:<14}   |")
        print("=" * 70)
        input("Press ENTER to continue...")
        os.system('cls')
