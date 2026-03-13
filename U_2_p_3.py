#Write a Python program to input marks of 4 subjects and display total, percentage, result and Grade. If Student is Fail display fail.
#En No. : 92400527146
# Input marks of 4 subjects
m1 = int(input("Enter marks of Subject 1: "))
m2 = int(input("Enter marks of Subject 2: "))
m3 = int(input("Enter marks of Subject 3: "))
m4 = int(input("Enter marks of Subject 4: "))

# Calculate total and percentage
total = m1 + m2 + m3 + m4
percentage = total / 4

# Check result and grade
if m1 < 40 or m2 < 40 or m3 < 40 or m4 < 40:
    result = "FAIL"
    grade = "With Held**"
else:
    result = "PASS"
    if percentage >= 75:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    else:
        grade = "D"

# Display output
print("\nTotal Marks:", total)
print("Percentage:", percentage, "%")
print("Result:", result)
print("Grade:", grade)
