#yo todays topic is about different types of methods
#so there are basically 3 types of methods

#1) Instance method -->	Works with object data
#first parameter is "self"
print("-----Instance method-----")
class Employee:
    def __init__(self, name, salary): #self refers to the current object
        self.name = name
        self.salary = salary

    def display(self):
        print("Name: ",self.name,"\nSalary: ", self.salary)
employee1=Employee("shareque", 112000)
employee1.display()

#2) Class method -->	Works with class-level data/attributes
#first parameter is "cls"
print("\n-----Class method-----")
class Employee:
    company = "Google"

    @classmethod            #We use the @classmethod decorator.
    def change_company(cls, new_company):
        cls.company = new_company
Employee.change_company("Microsoft")        #we called the method directly using the class, without creating an object
print(Employee.company)

#3) Static method -->	Utility functionality
#A static method doesn't automatically receive self or cls. It's useful for utility operations related to a class.
print("\n-----Static method-----")

class Employee:

    @staticmethod
    def is_valid_salary(salary):
        return salary > 0
print(Employee.is_valid_salary(95000))
print(Employee.is_valid_salary(-900))

#my challenge
print("\n-----My challenge-----")
class BankAccount:
    bank_name = "SBI"
    def __init__(self, account_holder, balance):
        if not self.is_valid_amount(balance):      
            raise ValueError("Invalid amount")  #new concept
        self.account_holder = account_holder
        self.balance = balance
    def display_account(self):
        print("Account holder: ", self.account_holder, 
              "\nBalance: ", self.balance,
                "\nBank: ", self.bank_name)
    @staticmethod
    def is_valid_amount(amount):
        return amount > 0
    
    def deposit(self, amount):
        self.balance += amount
        

    @classmethod
    def change_bank(cls, new_name):
        cls.bank_name = new_name


account1 = BankAccount("Shareque", 9500000)
account2 = BankAccount("Alia", 75000)

account1.display_account()
account1.deposit(2300)
account1.display_account()
print("\nAfter Bank change: ")
BankAccount.change_bank("HDFC")
account1.display_account()
print(account2.balance)
account1.bank_name = "HOI"
print(account1.bank_name)
