#objectives:

"""
1. store student names and marks
2. remove duplicate entries
3.find the highest and the lowest marks
4. search for student marks
5. sort students according to the marks
6. calculate the class average """

#first we'll create the student data
students = [
    {"name" : "Shareque", "marks" : 98},
    {"name" : "Farhan", "marks" : 90},
    {"name" : "Atharava", "marks" : 86},
    {"name" : "Monika", "marks" : 95},
    {"name" : "Divya", "marks" : 94},
    {"name" : "Atharava", "marks" : 96}
]

#now we'll remove the duplicate entries
unique_students = []
seen_names = set()             #creating a set

for student in students:
    if student["name"] not in seen_names:
        unique_students.append(student)
        seen_names.add(student["name"])
print("Unique entries:", unique_students)

#finding the highest and lowest marks
highest = max(unique_students, key = lambda s: s["marks"])
lowest = min(unique_students, key = lambda s: s["marks"])
print("Highest:", highest)
print("Lowest:", lowest)

#now for searching a student 
def search_student(unique_students, search_name):
    for student in students:
        if student["name"].lower() == search_name.lower():
            return student
    return None

result = search_student(students, "shareque")
if result:
    print("Student found:", result)
else:
    print("Student not found")

#now we'll sort the entries using the built-in function of python
sorted_students = sorted(
    unique_students, key = lambda s: s["marks"], reverse=True   #for highest to lowest
)
for student in sorted_students:
    print(student["name"], student["marks"]) 

#now calculating the class average
total = sum(student["marks"] for student in unique_students)
average = total / len(unique_students)
print("Average of class = ", average)