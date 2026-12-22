
print("===== STUDENT MARKS ANALYZER =====")

n = int(input("Enter number of students: "))

students = []

for i in range(n):
    print("\nStudent", i + 1)

    name = input("Enter student name: ")

    marks = []

    for j in range(5):
        while True:
            m = int(input(f"Enter subject {j + 1} marks (0-100): "))

            if 0 <= m <= 100:
                marks.append(m)
                break
            else:
                print("Invalid marks! Please enter 0 to 100.")

    total = sum(marks)
    average = total / 5
    highest = max(marks)

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 40:
        grade = "D"
    else:
        grade = "F"

    if average >= 40:
        result = "Pass"
    else:
        result = "Fail"

    print("\n----- STUDENT REPORT CARD -----")
    print("Student Name:", name)
    print("Subject Marks:", marks)
    print("Total Marks:", total, "/ 500")
    print("Average Marks:", average)
    print("Highest Marks:", highest)
    print("Grade:", grade)
    print("Result:", result)

    students.append(average)

print("\n===== CLASS SUMMARY =====")
print("Total Students:", n)

if len(students) > 0:
    print("Class Average:", sum(students) / len(students))
    print("Highest Student Average:", max(students))
else:
    print("No students available!")

print("\nThank you for using Student Marks Analyzer!")
