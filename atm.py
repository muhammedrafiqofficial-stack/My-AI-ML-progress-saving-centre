class ATM:
    def __init__(self, account_name: str, initial_balance: float = 0.0):
        self.account_name = account_name
        self.balance = float(initial_balance)

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += amount
        print(f"Successfully deposited ${amount:.2f}.")

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self.balance -= amount
        print(f"Successfully withdrew ${amount:.2f}.")

    def check_balance(self) -> float:
        print(f"Current balance: ${self.balance:.2f}")
        return self.balance

    def display_menu(self) -> None:
        print("\n=== ATM Menu ===")
        print("1. Check balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

    def run(self) -> None:
        print(f"Welcome, {self.account_name}!\n")
        while True:
            self.display_menu()
            choice = input("Choose an option: ").strip()

            if choice == "1":
                self.check_balance()
            elif choice == "2":
                try:
                    amount = float(input("Enter deposit amount: ").strip())
                    self.deposit(amount)
                except ValueError as error:
                    print(f"Error: {error}")
            elif choice == "3":
                try:
                    amount = float(input("Enter withdrawal amount: ").strip())
                    self.withdraw(amount)
                except ValueError as error:
                    print(f"Error: {error}")
            elif choice == "4":
                print("Thank you for using the ATM. Goodbye!")
                break
            else:
                print("Invalid option. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    account_name = input("Enter account name: ")
    atm = ATM(account_name, initial_balance=0.0)
    atm.run()
