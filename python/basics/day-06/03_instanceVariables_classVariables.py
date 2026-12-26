"""
Instance variable	                Class variable
Belongs to an individual object	    Shared by the class
Can differ between objects	        Common default value
Defined using self	                Defined inside the class, outside methods"""

class Employee:
    company = "Google"                  #Class variable  -->like global variable --.but it belongs to class

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary                #Instance variable --> like local variable -->but it belongs to object
    def employee_info(self):    
        print("Employee name: ", self.name)
        print("Salary: ", self.salary)
        print("Company name: ", self.company)

employee1 = Employee("Shareque", 230000)
employee2 = Employee("lia", 130000)
employee3 = Employee("lina", 75000)

employee1.employee_info()
employee2.employee_info()
employee3.employee_info()

#changing/overriding the class variable
Employee.company = "Microsoft"
print("\nAfter chaning the company in class variable: ")
employee1.company = "Apple"         #attribute lookup and shadowing --> first the instance variable is checked and if attribute isn't found then class variable is used...

employee1.employee_info()
employee2.employee_info()
employee3.employee_info()
