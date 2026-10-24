class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def show(self):
        print("Account Holder:", self.name)
        print("Balance: ", self.balance)


    @classmethod
    def deposit(cls, account, amount):
        account.balance += amount
        print("Deposited : ", amount)
        print("Balance : ", account.balance)

    @classmethod
    def withdraw(cls, account, amount) :
        account.balance -= amount
        print("Withdrawn : ", amount)
        print("Balance : ", account.balance)

    @staticmethod
    def check_balance(balance):
        if balance > 10000:
            print("Sufficient Balance")
        else:
            print("Insufficient Balance")
    
a1 = BankAccount("Aditi", 500000)
a1.show()
a1.deposit(a1, 5000)
a1.withdraw(a1, 500000)
a1.check_balance(a1.balance)
