#1
class Bankaccount:
    def __init__(self,account_holder,balance=0):
        self.account_holder=account_holder
        self.balance=balance

    def deposit(self,amount):
        self.balance+=amount
        return self.balance
    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance-=amount
        else:
            return "Insufficient funds"
        return self.balance
    def check_balance(self):
         return self.balance
    def account_info(self):
         return f"Holder:{self.account_holder},Balance:{self.balance}"

account=Bankaccount("Alice",1000)
account.deposit(500)
account.withdraw(200)
print(account.check_balance())
print(account.account_info())

#2
class Employee:
    def get_details(self):
        return "Employee details"

class Manager(Employee):
    def __init__(self, dept):
        self.dept = dept

    def get_details(self):
        return f"Manager, Dept: {self.dept}"

class Developer(Employee):
    def __init__(self, lang):
        self.lang = lang

    def get_details(self):
        return f"Developer, Language: {self.lang}"

emp_list = [Manager("HR"), Developer("Python")]

for e in emp_list:
    print(e.get_details())


    
    


