class BankAccount:
    def __init__(self, acc_no, balance):
        self.acc_no = acc_no
        self.balance = balance

    def display(self):
        print("Customer Account Number:", self.acc_no)
        print("Balance in account: ", self.balance)
        print("Interest of 3 months: ", round(self.balance*0.0175,2))

    def __del__(self):
        print("Customer account details are closed.")


c1 = BankAccount(5336, 450000)

c1.display()

del c1
        
