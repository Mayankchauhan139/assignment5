student_marks={
    "abhi":85,
    "shiv":25,
    "someone":45,
    "aman":75,
}
name=input("enter the student's name: ")
print(f"{name}'s marks: {student_marks[name]}") if name in student_marks else print(f"{name} not found")