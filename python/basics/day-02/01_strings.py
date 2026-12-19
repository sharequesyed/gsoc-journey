#string operations
name = input("Enter your name: ")
if name:

    print(len(name))
    print(name.upper())
    print(name.lower())
    print(name[0], name[-1])
    print(name[::-1])

else:
    print("Name cannot be empty")
