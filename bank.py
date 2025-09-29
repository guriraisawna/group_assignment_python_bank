# Bank class - Gurpreet work
from customer import Customer
from account import Account
from transaction import Transaction

class Bank:
    def __init__(self, name):
        self.name = name
        self.customers = []
        self.transactions = []

    def add_customer(self, customer):
        self.customers.append(customer)

    def make_transaction(self, transaction_id, account, amount, type):
        if type == "deposit":
            account.deposit(amount)
        elif type == "withdraw":
            account.withdraw(amount)
        t = Transaction(transaction_id, account, amount, type)
        self.transactions.append(t)
        return t

    def list_customers(self):
        print("\n--- Bank Customers ---")
        for c in self.customers:
            print(f"{c.customer_id}: {c.name} ({c.email})")

    def list_transactions(self):
        print("\n--- Transactions ---")
        for t in self.transactions:
            t.transaction_details()

# Demo run (Urvish: Person/Customer/Account, Gurpreet: Bank/Transaction)

my_bank = Bank("Urvish & Gurpreet Bank")

# Urvish create customer and account
c1 = Customer("Ravi Kumar", "ravi@example.com", "C101")
acc1 = Account("A501", 500)
c1.add_account(acc1)
my_bank.add_customer(c1)

# Gurpreet do transactions
my_bank.make_transaction("T1001", acc1, 200, "deposit")
my_bank.make_transaction("T1002", acc1, 100, "withdraw")

# Urvish create customer and account
c2 = Customer("Urvish and Gurpreet", "u&g@example.com", "C101")
acc2 = Account("A502", 1500)
c2.add_account(acc2)
my_bank.add_customer(c2)

# Gurpreet do transactions
my_bank.make_transaction("T1001", acc2, 2000, "deposit")
my_bank.make_transaction("T1002", acc2, 1000, "withdraw")

# Show details
my_bank.list_customers()
my_bank.list_transactions()
