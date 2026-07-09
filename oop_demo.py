from abc import ABC, abstractmethod


class Account(ABC):
    def __init__(self, account_holder, account_number, balance=0):
        self._account_holder = account_holder
        self._account_number = account_number
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            return "Deposit amount must be positive."
        self.__balance += amount
        return f"Deposited ${amount}. New balance: ${self.__balance}"

    def withdraw(self, amount):
        if amount <= 0:
            return "Withdrawal amount must be positive."
        if amount > self.__balance:
            return "Insufficient funds."
        self.__balance -= amount
        return f"Withdrew ${amount}. New balance: ${self.__balance}"

    def get_balance(self):
        return self.__balance

    def get_account_summary(self):
        return f"Account Holder: {self._account_holder}\nAccount Number: {self._account_number}\nBalance: ${self.get_balance()}"

    @abstractmethod
    def calculate_monthly_fee(self):
        pass


class SavingsAccount(Account):
    def calculate_monthly_fee(self):
        return 10


class CurrentAccount(Account):
    def calculate_monthly_fee(self):
        return 25


class Bank:
    def __init__(self, name):
        self._name = name
        self._accounts = {}

    def create_account(self, account_type, account_holder, account_number, balance=0):
        if account_type.lower() == "savings":
            account = SavingsAccount(account_holder, account_number, balance)
        elif account_type.lower() == "current":
            account = CurrentAccount(account_holder, account_number, balance)
        else:
            raise ValueError("Unsupported account type")

        self._accounts[account_number] = account
        return account

    def get_account(self, account_number):
        return self._accounts.get(account_number)

    def get_accounts(self):
        return list(self._accounts.values())

    def apply_monthly_fees(self):
        for account in self._accounts.values():
            fee = account.calculate_monthly_fee()
            account.withdraw(fee)


class Customer:
    def __init__(self, name, customer_id):
        self.__name = name
        self.__customer_id = customer_id

    def get_customer_info(self):
        return f"Customer: {self.__name} | ID: {self.__customer_id}"


def display_account(account):
    print(account.get_account_summary())
    print(f"Monthly fee: ${account.calculate_monthly_fee()}")


def main():
    bank = Bank("Skyline Bank")

    print("Banking System Demo")
    print("=" * 25)

    customer_name = input("Enter customer name: ").strip()
    customer_id = input("Enter customer ID: ").strip()
    customer = Customer(customer_name, customer_id)

    account_type = input("Enter account type (savings/current): ").strip().lower()
    account_number = input("Enter account number: ").strip()
    initial_balance = float(input("Enter initial balance: "))

    account = bank.create_account(account_type, customer.get_customer_info(), account_number, initial_balance)

    print("\nCustomer Details")
    print(customer.get_customer_info())

    deposit_amount = float(input("Enter deposit amount: "))
    print(account.deposit(deposit_amount))

    withdraw_amount = float(input("Enter withdrawal amount: "))
    print(account.withdraw(withdraw_amount))

    print("\nAccount Details")
    display_account(account)

    print("\nApplying monthly fees...")
    bank.apply_monthly_fees()
    print(f"Final balance after fees: ${account.get_balance()}")


if __name__ == "__main__":
    main()
