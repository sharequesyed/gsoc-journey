#instead of creating separate variables for every entry, we can create a reusable blueprint called as CLASS

#Example:
#student management system using OOP
class Student:
    def display(self):
        print("Student details")
student1 = Student()
student2 = Student()
student1.display()
student2.display()


class Laptop:
    def show_details(self):       #method
        print("Brand: Dell ")
        print("RAM: 16GB")
        print("Processor: Intel i5 ")

laptop1 = Laptop()      #creating objects
laptop2 = Laptop()


laptop1.show_details()          #calling method on the objects
laptop2.show_details()

#both objects currently display the same details because the values are hardcoded inside the method.
#so we'll use construtors to pass the details while creating objects...


