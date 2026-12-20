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

 
'''imp'''#enumerate()  --> print every item in a list along with its index. same as range(len())
languages = ["Python", "C++", "Java"]

for index, language in enumerate(languages, start=1): #we can also start from indeing from 1..
    print(index, language)


print("------nested loops-----------")
for i in range(3):
    for j in range(2):
        print(i,j)                       

print("------break-----------")
for i in range(5):
    if i ==2:
        break           #breaks immedietly after the iteration
    print(i)
print("------continue-----------")
for i in range(5):
    if i ==2:
        continue            #skips the iteration and continues further
    print(i)

print("-------While loop----------")
#A while loop continues executing as long as its condition is true.
i = 1
while i <=5:
    print(i)
    i +=1                       #increases the value by 1 in while loop


for i in range(2,6):
    print(i)