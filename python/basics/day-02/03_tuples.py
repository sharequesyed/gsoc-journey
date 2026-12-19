#tuples are same to lists but we cannot change the values after creation

cities = ("mumbai", "pune", "aurangabad", "bangalore", "hyderabad")
print("First city is ",cities[0], "and last city is ", cities[-1])
print("total cities in the tupple is ", len(cities))
n = input("Enter name of the city: ")
if n.lower() in cities:
    print("city exists")
else:
    print("city does not exists")