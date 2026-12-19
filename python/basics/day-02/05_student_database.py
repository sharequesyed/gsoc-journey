#tell me about this how to make, i dont know how do we create for three students, do we make 3 dictionaries??

student1 = {
    "name" : "Shareque",
    "roll no" : "23",
    "marks" : "98"

}
student2 = {
    "name" : "Tareque",
    "roll no" : "59",
    "marks" : "99"

}
student3 = {
    "name" : "Zayyan",
    "roll no" : "21",
    "marks" : "96"

}

print("Student 1 = ",student1["name"])
print("Student 2 = ",student2["name"])
print("Student 3 = ",student3["name"])


#how do we calculate highest in the dictionary

highest = student1
if student2["marks"] > student1["marks"]:
    highest = student2
if student3["marks"] > highest["marks"]:
    highest = student3

print("Highest marks is scored by", highest["name"], "having", highest["marks"], "marks")


maxMarks = [student1["marks"], student2["marks"], student3["marks"]]
print("max marks scored is ",max(maxMarks), "by", highest['name'] )