# Write a program to input a number and display whether number is prime or not.
# En No. : 92400527146

num = int(input("Enter a Number: "))

if num <= 1:
    print("Not Prime")
else:
    for i in range(2, num):
        if num % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")
