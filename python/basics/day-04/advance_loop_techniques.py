""" #traditional approach 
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

print("------zip()-----------")
#Working with multiple lists
names = [ "Shareque", "Tareque", "Rizwan"]
marks = [ 96, 97, 98]

for names, marks in zip(names, marks):
    print(names, marks)

#working with dictionary
names = [ "Shareque", "Tareque", "Rizwan"]
marks = [ 96, 97, 98]
student_marks = dict(zip(names, marks))
print(student_marks)

print("------map()-----------")
#map() applies the function to every element
numbers = [1,2,3,4,5]

def cube(n):
    return n*n*n
result = list(map(cube, numbers)) 
print(result)

print("------filter()-----------")
#selects the element based on the condition
numbers = [i for i in range(15)] or  list(range(15))
result = list(filter(lambda n: n%2 ==0, numbers))
def cube(result):
    return result*result*result
cubed = list(map(cube, result))
print(cubed)

print("------iterable-----------")
#An object you can loop over, such as a list, tuple or string. we use next()
numbers = list(range(3))
iterator = iter(numbers)
print(next(iterator))
print(next(iterator))
print(next(iterator))"""

print("------generator-----------")
#the generator produces on value at a time instead of creating  the entire sequence  in the memeory
def generate_numbers():
    yield 1
    yield 2 #yield produces a value and pauses the generator, allowing it to continue later.
    yield 3

numbers = generate_numbers()

for num in numbers:
    print(num)