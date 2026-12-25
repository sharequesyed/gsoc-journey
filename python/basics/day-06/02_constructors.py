#Constructors (__init__)
print("-------Constructors-------")
#Instead of hardcoding laptop details, let's pass them while creating objects.
class Laptop:
    def __init__(self, brand, ram, processor):
        self.brand = brand
        self.ram = ram
        self.processor = processor
    def show_details(self):
        print("Brand: ", self.brand)
        print("RAM: ", self.ram)
        print("Processor: ", self.processor)

laptop1 = Laptop("Dell", "16GB", "Intel i5")
laptop2 = Laptop("Asus", "128GB", "AMD 99800XD")

laptop1.show_details()
laptop2.show_details()

#my challenge: 
class Employee:
    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary

    def display_info(self):
        print("Name of the employee: ", self.name)
        print("Employee ID: ", self.employee_id)
        print("Salary: ", self.salary)

    def annual_salary(self):
        return self.salary*12

    def give_raise(self, percentage):
        new_salary = self.salary * (1+ percentage/100)
        self.salary = new_salary        #we can modify the object's state


employee1 = Employee("Shareque", "CS2223", 950000)
employee2 = Employee("Alia", "CS2220", 75000)

employee1.display_info()
employee2.display_info()

employee2.give_raise(13)        #after calling the method, the state of the object is changed

employee2.display_info()

print("employee1 salary: ",employee1.annual_salary())
print("employee2 salary: ",employee2.annual_salary())

