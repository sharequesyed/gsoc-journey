#searching means finding a particular element in the collection
#there are two fundamental algorithms

#1) Linear Search
#checks element one by one until the element is found
print("----------Linear Searching---------")

def linear_search(numbers, target):

    for i in range(len(numbers)):
        if numbers[i] == target:
            return i
    return -1

numbers = [1,2,3,4,5,6,7,8,9]

result = linear_search(numbers, 5)
print(result)

#2) Binary search
#for a sorted collection, it searches by halving the collection until the element is found
print("----------Binary Searching---------")

def binary_search(numbers, target):
    low = 0
    high = len(numbers) - 1

    while low <= high:
        mid = (low + high) // 2

        if numbers[mid] == target:
            return mid
        elif numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

numbers = [1,2,3,4,5,6,7,8,9]
result = binary_search(numbers, 8)
print(result)