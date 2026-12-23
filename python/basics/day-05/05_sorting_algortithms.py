#arranging elements in a particular order

#1) Bubble sort
#Repeatedly compares adjacent elements and swaps them if they are in the wrong order.
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
       for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr
numbers = [5, 2, 8, 1, 3]
print(bubble_sort(numbers))

#2) Selection sort
#Finds the smallest element and places it at the beginning. Then repeats for the remaining elements.
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr
numbers = [64, 25, 12, 22, 11]
print(selection_sort(numbers))

#3) Merge sort
#Divide the array into smaller parts,, Sort the smaller parts,, Merge them into one sorted array
def merge_sort(arr):

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
numbers = [38, 27, 43, 3, 9, 82, 10]
print(merge_sort(numbers))

