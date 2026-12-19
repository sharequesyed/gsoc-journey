def avgNum(a,b,c):
    total = a + b + c
    avg = total / 3
    return avg

a =int(input("Enter first number: "))
b=int(input("Enter second number: "))
c=int(input("Enter third number: "))

result = avgNum(a,b,c)       #store the return result in variable 
print("Average = ", result)  #print the stored value 