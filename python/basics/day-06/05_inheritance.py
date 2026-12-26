#What is inheritence -->Inheritance allows one class to acquire the attributes and methods of another class.

class Animal:           #Parent class  aka "Superclass"
    def eat(self):
        print("Animal is eating")

class Dog(Animal):      #Child class  aka  "Subclass"
    def bark(self):
        print("Dog is barking")
dog1 = Dog()
dog1.eat()          #we never defined the eat() in Dog, but we can use it from the Animal...
dog1.bark()         #we reused the code -->code reusablity

#super() function
#Calls the parent class constructor
class Person:
    def  __init__(self, name):
        self.name = name
class Student(Person):
    def __init__(self, name, branch):
        super().__init__(name)          #Calls Person.__init__ to set self.name
        self.branch = branch

    def display(self):
        print("Name: ", self.name)
        print("Branch: ", self.branch)

s1 = Student("Shareque", "CSE")
s1.display()


'''
#typers of inheritence
1. Single inheritence --> One parent → one child.
2. Multilevel inheritence --> Grandparent → Parent → Child.
3. Hierarchial inheritence --> One parent → multiple children.
4. Multiple inheritence --> Multiple parents → one child.
'''

#Method Resolution Order (MRO).
class A:
    def show(self):
        print("A")

class B(A):
    def show(self):
        print("B")

class C(B):
    pass

obj = C()
print(C.mro())
obj.show()
'''Python searches for the method in this order:
1. C — no show() method.
2. B — found show()!
3. A — search stops because the method was found.
This lookup order is called Method Resolution Order (MRO).'''


#my challenge
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_info(self):
        print("Employee name: ", self.name)
        print("Salary: ", self.salary)
    def work(self):
        print("Employee is working")

class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language

    def write_code(self):
        print("Programming language used: ", self.programming_language)
    def work(self):
        print("Developer is writing software")      #overriding the method of class Employee:


developer1 = Developer("Shareque", 122000, "Python")
developer2 = Developer("Alia", 75000, "Java")

developer1.display_info(), developer1.work(), developer1.write_code(), print("\n")
developer2.display_info(), developer2.work(), developer2.write_code()
