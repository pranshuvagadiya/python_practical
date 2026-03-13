#Python program to calculate Compound Interest
#En no. : 92400527146
p = float(input("Enter Principal Amount :"))
r = float(input("Enter Rate of Interest :"))
t = float(input("Enter Time (in years) :"))

ci = p * (1 + r/100) ** t - p

print("Compound Interest =",ci)
