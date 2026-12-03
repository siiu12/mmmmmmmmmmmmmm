import sys
num1 = int(input("enter the first number:",file=sys.stderr))
num2 = int(input("enter the second number:",file=sys.stderr))
total = num1 + num2
print(total)
print("the sum of two numbers is:",total,file=sys.stderr)
