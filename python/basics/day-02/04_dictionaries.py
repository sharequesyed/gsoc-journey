student = {
    "name" : "Shareuqe",
    "age" : "18",
    "branch" : "CSE",
    "CGPA" : "8.9"
}

print(student["name"])
print(student["age"])
print(student["branch"])
print(student["CGPA"])

student["College"] = "DIEMS"
print(student["College"])

student["CGPA"] = "9.04"

print("Updated CGPA = ",student["CGPA"])