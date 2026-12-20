#traditional approach 
squares = []

for i in range(1, 6):
    squares.append(i * i)

print(squares)

#using list comprehension   ----> making lists
print("------List comprehension-----------")
#syntax:- new_list = [expression for item in iterable]

#for squares
squares = [i * i for i in range(1, 6)]
print(squares)

#for cubes
cubes = [i*i*i for i in range(2,5)]
print(cubes)

#for even numbers
even_numbers = [i for i in range(2,15) if i%2==0]
print(even_numbers)

#we can also transform the elements
numbers = [1, 2, 3, 4, 5,6,8,10]

squares = [n**2 for n in numbers if n % 2 == 0]

print(squares)


print("------Dictionary comprehension-----------")
#making a dictionary 
numbers = [1, 2, 3, 4, 5]
squares = {n: n**2 for n in numbers}          #n becomes the key and n**2 becomes the value
print(squares)
