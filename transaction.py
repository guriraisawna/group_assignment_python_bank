# Transaction class - Gurpreet work
class Transaction:
    def __init__(self, transaction_id, account, amount, type):
        self.transaction_id = transaction_id
        self.account = account
        self.amount = amount
        self.type = type  # deposit or withdraw

    def transaction_details(self):
        print(f"Transaction {self.transaction_id}: {self.type} ${self.amount} | Account {self.account.account_number}")
