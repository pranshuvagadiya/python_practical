#Write a program to print all prime numbers between 1 to 100.
#En No. : 92400527146

for num in range(2, 101):
    count = 0

    for i in range(2, num):
        if num % i == 0:
            count = 1
            break

    if count == 0:
        print(num)
        
