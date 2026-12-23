#Task 2: Given two lists of names and marks, use zip() to print each student's name and marks.

names = ["shareque", "tareque", "zayyan","rizwan"]
marks = [98,99,96,99]
result = list(zip(names, marks))
for name, mark in result:
    print(name, ":", mark)