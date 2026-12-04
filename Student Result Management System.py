print("STUDENT RESULT MANAGEMENT SYSTEM")

# Enter student details
name = input("Enter Student Name: ")
roll = input("Enter Roll Number: ")

# Enter subject marks
m1 = int(input("Enter English Marks: "))
m2 = int(input("Enter Maths Marks: "))
m3 = int(input("Enter Science Marks: "))
m4 = int(input("Enter Computer Marks: "))
m5 = int(input("Enter Physics Marks: "))

# Calculate total and percentage
total = m1 + m2 + m3 + m4 + m5
percentage = total / 5

# Calculate result and grade
if min(m1, m2, m3, m4, m5) < 35:
    result = "FAIL"
    grade = "F"
else:
    result = "PASS"

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "E"

# Display result
print("\n----- STUDENT RESULT -----")
print("Name:", name)
print("Roll Number:", roll)
print("Total Marks:", total, "/ 500")
print("Percentage:", percentage, "%")
print("Grade:", grade)
print("Final Result:", result)
