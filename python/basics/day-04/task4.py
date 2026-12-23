#Task 4: Create a generator that yields numbers from 1 to 5 using yield.
def generator():
    yield 1
    yield 2
    yield 3
    yield 4
    yield 5

numbers = generator()
for num in numbers:
    print(num)