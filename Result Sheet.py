students = int(input("How many student"))
print("Total Students:",students)

for i in range(students):

    name = input("Enter student name: ")

    marks = int(input("Enter marks: "))

    print(name, marks)


    while marks < 0 or marks > 100:

     print("Invalid Marks!")

    marks = int(input("Enter marks again: ")) 

if marks >= 80:
    grade = "A+"
    gpa = 5.00

elif marks >= 70:
    grade = "A"
    gpa = 4.00

elif marks >= 60:
    grade = "A-"
    gpa = 3.50

elif marks >= 50:
    grade = "B"
    gpa = 3.00

elif marks >= 40:
    grade = "C"
    gpa = 2.00

elif marks >= 33:
    grade = "D"
    gpa = 1.00

else:
    grade = "F"
    gpa = 0.00
    
total = 0
passed = 0
failed = 0
a_plus = 0

total = total + marks

if marks >= 33:
    passed = passed + 1

else:
    failed = failed + 1

if grade == "A+":
    a_plus = a_plus + 1

highest = -1
topper = ""

if marks > highest:
    highest = marks
    topper = name
print("Highest Marks:", highest)
print("Topper:", topper)

lowest = 101
lowest_name = ""
if marks < lowest:
    lowest = marks
    lowest_name = name
if students > 0:
    average = total / students
    print(f"Average Marks: {average:.2f}")

else:
    print("কোনো শিক্ষার্থী নেই")

    print(f"{'Name':<10} {'Marks':<8} {'Grade':<8} {'GPA':<5}")

print(f"{name:<10} {marks:<8} {grade:<8} {gpa:<5}")
