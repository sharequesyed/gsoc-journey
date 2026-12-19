#Dictionaries store data in key-value pairs

student = {
    "name" : "Shareque",
    "age" : 18,
    "branch" : "CSE",
    "CGPA" : 8.9
}

print(student["name"])
print(student["age"])
print(student["branch"])
print(student["CGPA"])

student["College"] = "DIEMS"         #create new key
print(student["College"])

student["CGPA"] = "9.04"             #modify a key

print("Updated CGPA = ",student["CGPA"])


for key, value in student.items():       #looping in dictionary
    print(key, ":", value)