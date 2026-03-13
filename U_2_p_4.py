#Write a program to input a number and display Table of that number.
#En No. : 92400527146

#Input a Number
num = int(input("Enter a Number : "))

#Table display
for i in range(1,11):
    print(num, "x", i, "=", num * i)
