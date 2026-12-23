names = ["Ali", "Sara", "Rahul", "Ayesha", "Shareque" ]
marks = [35, 92, 35, 78, 98]

students = dict(zip(names, marks))

passed = [name for name, mark in students.items() if mark >= 40]

failed = [name for name, mark in students.items() if mark < 40]

print("Student records:", students)
print("Passed:", passed)
print("Failed:", failed)
print("Average:", sum(marks) / len(marks))