#Write a program to check age category.
#En No. : 92400527146

age = int(input("Enter your age :"))

if age < 12:
    print("You are Kid")
elif age >= 12 and age <= 17:
    print("You are Teenager")
elif age >= 18 and age <= 60:
    print("You are an Adult")
else:
    print("You are Senior Citizen")
