def student_result(name, marks):
    print("Student name: ", name)
    print("Student marks: ", marks)

    if marks >= "40":
        print("PASS")
    else:
        print("FAIL")

name = input("Enter your name: ")
marks = input("Enter your marks: ")
student_result(name, marks)