"""Task 1: Given a list of numbers, create a new list containing only the squares
 of even numbers using list comprehension."""
 
numbers = [1,2,3,4,5,6]
"""even_numbers = list(filter(lambda n: n%2 ==0, numbers))
def square(even_numbers):
    return even_numbers*even_numbers
result = list(map(square, even_numbers))
print(result)

"""

#using list comprehension
result = [n**2 for n in numbers if n%2 ==0]
print(result)