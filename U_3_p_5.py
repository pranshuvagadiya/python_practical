#Write a program to print factorial number using function.
#En No. : 92400527146

def factorial(num):
    fact = 1
    for i in range(1, num + 1):
        fact = fact * i
    return fact

n = int(input("Enter a Number :"))
print("Factorial of", n, "=", factorial(n))
