#Write a program to input a number and display Factorial of that number.
#En No. : 92400527146

num = int(input("Enter a Number :"))

fact = 1
#Calculating Factorial
for i in range(1, num + 1):
    fact = fact * i

print("Factorial of", num, "=", fact)
