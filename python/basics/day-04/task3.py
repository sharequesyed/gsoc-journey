#Task 3: Use filter() to extract all numbers greater than 50 from a list.

numbers = [100,25,23,96,89,76,56,23,63,45,65]
greater = list(filter(lambda n : n> 50, numbers))
for index, numbers in enumerate(greater, start = 1): 
    print(index, numbers)

