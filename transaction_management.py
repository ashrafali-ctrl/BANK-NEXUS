"""Read-only transaction history tools for bank managers."""

import os
class TransactionManagement:
    # Set up transaction management and start its menu.
    def __init__(self, database):
        self.database = database
        self.run()

    # Display and handle transaction management options.
    def run(self):
        actions = {
            "1": self.view_all_transactions,
            "2": self.search_transaction,
            "3": self.view_account_transactions,
            "4": self.view_by_deposite,
            "5": self.view_by_withdraw,
            "6": self.view_by_transfer,
        }
        while True:
            print("\n" + "=" * 42)
            print("TRANSACTION MANAGEMENT")
            print("=" * 42)
            print("1. View all transactions")
            print("2. Search transaction by ID")
            print("3. View account transactions")
            print("4. View deposits")
            print("5. View withdrawals")
            print("6. View transfers")
            print("7. Return to manager menu")
            print("=" * 42)
            choice = input("Select an option => ").strip()
            os.system('cls')
            if choice in ('7',"exit"):
                return
            action = actions.get(choice)
            if action is None:
                print("!----- INVALID CHOICE -----!")
                continue
            action()

    # Display transactions of DEPOSITE
    def view_by_deposite(self):
        self.view_by_type("DEPOSIT")

    # Display transactions of WITHDRAWAL
    def view_by_withdraw(self):
        self.view_by_type("WITHDRAWAL")

    # Display transactions of TRANSFER
    def view_by_transfer(self):
        self.view_by_type('TRANSFER')
    
    # Display all transaction records.
    def view_all_transactions(self):
        self._show(self.database.fetch_transactions())

    # Find a transaction by its ID.
    def search_transaction(self):
        transaction_id = input("Transaction ID => ").strip()
        if not transaction_id.isdigit():
            print("!----- ENTER A VALID TRANSACTION ID -----!")
            return
        self._show(self.database.fetch_transactions(transaction_id=int(transaction_id)))

    # Display transactions for an account.
    def view_account_transactions(self):
        account_id = input("Account ID => ").strip()
        if not account_id or len(account_id) != 10:
            print("!----- ACCOUNT ID CANNOT BE EMPTY OR INVALID ID -----!")
            input('press ENTER to continue ...')
            os.system('cls')
            return
        self._show(self.database.fetch_transactions(account_id=account_id))

    # Display transactions of the requested type.
    def view_by_type(self, transaction_type):
        self._show(self.database.fetch_transactions(transaction_type=transaction_type))


    # Print transaction records in a readable format.
    @staticmethod
    def _show(transactions):
        if transactions is False:
            return
        if not transactions:
            print("No transactions found.")
            input("Press ENTER to continue...")
            os.system('cls')
            return

        print("=" * 111)
        print(f"| {'ID':<10} {'TYPE':<12} {'FROM ACCOUNT':<16} {'TO ACCOUNT':<16} {'AMOUNT':<15} {'DATE':<30}    |")
        print("=" * 111)
        for transaction in transactions:
            from_account = transaction["from_account_id"] or "-"
            to_account = transaction["to_account_id"] or "-"
            print(
                f"| {transaction['transaction_id']:<10} "
                f"{transaction['transaction_type']:<12} "
                f"{from_account:<16} {to_account:<16} "
                f"{str(transaction['amount']):<15} "
                f"{str(transaction['transaction_date']):<30}  |"
            )
        print("=" * 111)
        input("Press ENTER to continue...")
        os.system('cls')
