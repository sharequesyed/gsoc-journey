#05 Grade calculator

DMS = int(input("Enter your DMS marks: "))
DS = int(input("Enter your DS marks: "))
DBMS = int(input("Enter your DBMS marks: "))
OOP = int(input("Enter your OOP marks: "))
OS = int(input("Enter your OS marks: "))

if DMS >= 0 and DMS <=100 and DS >= 0 and DS <=100 and DBMS >= 0 and DBMS <=100 and OOP >= 0 and OOP <=100 and OS >= 0 and OS <=100:
    total = DMS + DS + DBMS + OOP + OS
    average = total / 5

    if average >=90 and average <= 100:
        print("Grade: A")
    elif average >= 80 and average < 90:
        print("Grade: B")
    elif average >= 70 and average < 80:
        print("Grade: C")
    elif average >= 60 and average < 70:
        print("Grade: D")
    elif average <60:
        print("Grade: F")

else: 
    print("Enter numbers between 0-100!!")

