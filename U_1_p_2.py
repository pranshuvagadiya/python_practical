a = int(input("Enter first number:"))
b = int(input("Enter second number:"))

print("---Choose an Operator from the following---")
print("|  + Addition       |")
print("|  - Subtraction    |")
print("|  * Multiplication |")
print("|  / Division       |")

op = input("Enter Operator:")

if op == "+":
    print("Result:",a+b)
elif op == "-":
    print("Result:",a-b)
elif op == "*":
    print("Result:",a*b)
elif op == "/":
    if b != 0:
        print("Result:",a/b)

    else:
        print("Division by zero not allowed")

else:
    print("Invalid Operator")
    
