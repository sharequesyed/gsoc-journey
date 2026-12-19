marks = [89,56,98,87,96]

for mark in marks:
    print(mark)
#cannot be able to find the sum 
#but i know we have to find the sum and then do avg = sum / len(marks)
total = sum(marks)
avg = total / len(marks)
print(avg)
marks.sort()
print("Sorted list = ", marks)
print("Lowest marks = ",marks[0], "; Highsest marks = ",marks[-1])