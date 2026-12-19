#02 Simple calculator
a = int(input("Enter your first number: "))
b = int(input("Enter your second number: "))

print("Sum = ", a+b)
print("Difference = ", a-b)
print("Product = ", a*b)
if b != 0:
    print("Division = ", a/b)
    print("Remainder = ", a%b)
else:
    print("Cannot divide by 0!!")