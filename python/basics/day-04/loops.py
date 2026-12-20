#for variable in sequence

for i in range(5):
    print(i)
print("-----------------")
for i in range(2,6):
    print(i)
print("-----------------")
for i in range(0,10,2):     #(start, stop, step)
    print(i)
print("-----------------")      
for i in range(10,6,-1):        #print backward
    print(i)
print("------looping in list-----------")

marks = [85, 90, 76, 95, 88]       

for mark in marks:
    print(mark)

print("------looping in string-----------")
name = "Python"

for letter in name:
    print(letter)

print("------looping in dictionary-----------")
student = {
    "name": "Shareque",
    "branch": "CSE",
    "college": "DIEMS"
}

for key, value in student.items():
    print(key, ":", value)