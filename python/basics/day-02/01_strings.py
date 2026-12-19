#string is a collection of characters

#strings are mutable --> cannot directly change the indiviual characters
#string operations

name = input("Enter your name: ")
if name:

    print(len(name))                #length of string
    print(name.upper())
    print(name.lower())
    print(name[0], name[-1])
    print(name[::-1])               #inverse the string 

else:
    print("Name cannot be empty")
