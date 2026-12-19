def addition(a,b):
    return a+b
def difference(a,b):
    return a-b
def product(a,b):
    return a*b
def division(a,b):
    return a/b


print("1.Addition")
print("2.Substraction")
print("3.Multiplication")
print("4.Division")
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

operation = input("Enter the operation to be used: ")
if "1":
    result = addition(a, b)
    print(result)
elif "2":
    result = difference(a, b)
    print(result)
elif "3":
    result = product(a, b)
    print(result)
elif "4":
    if b != 0:
        result = division(a, b)
        print(result)
    else:
        print("Cannot divide by 0")
else:
    print("Enter valid numbers!!")


