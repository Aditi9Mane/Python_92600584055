class Bank:
    def display(self):
        print("Welcome to Bank")

class Savings(Bank):
    def display(self, balance):
        self.balance = balance
        print("Savings Account")
        print("Balance with Interest: ", balance*0.06 + balance)

    def fd(self, fd_amount):
        self.fd_amount = fd_amount
        print("Customer has a fix deposit of", fd_amount)

    def __add__(self, other):
        return self.balance + self.fd_amount

class Current(Bank):
    def display(self, balance):
        print("Current Account")
        print("Current Account Balance with Interest: ", balance*0.035 + balance)

class Customer(Savings, Current):
    pass


print("Method Resolution Order")
c = Customer()
c.display(45000)

print(Customer.mro())

print("\nMagic Method")
s1 = Savings()
s1.display(50000)
s1.fd(500000)

print("Total amount the customer has as savings", s1 + s1)