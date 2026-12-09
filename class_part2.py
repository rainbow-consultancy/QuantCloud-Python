# instance variables vs class variables

class BankAccount:
    bank_name = "HDFC Bank Pvt Ltd"  # class variable
    
    def __init__(self, owner, balance):
        self.owner = owner # intance variables
        self.balance = balance

a = BankAccount("Sandeep", 100000)
b = BankAccount("Punith", 60000)

print(a.bank_name)

BankAccount.bank_name = "ICICI Bank Pvt Ltd"
print(a.bank_name)

a.bank_name = "UNION BANK"
print(a.bank_name)
print(b.bank_name)


