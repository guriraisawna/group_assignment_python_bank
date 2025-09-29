# Customer class - Urvish work (inherit Person)
from person import Person

class Customer(Person):
    def __init__(self, name, email, customer_id):
        super().__init__(name, email)
        self.customer_id = customer_id
        self.accounts = []  # list of accounts

    def add_account(self, account):
        self.accounts.append(account)
        print(f"{self.name} opened account {account.account_number}.")
