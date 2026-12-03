'''
#1
num = int(input("Enter a number: "))
if num > 0:
    print("Positive")
elif num == 0:
    print("Zero")
else:
    print("Negative")
#2
char= input("Enter a character: ")
if char.lower() in ['a', 'e', 'i', 'o', 'u']:
    print("The character is a vowel.")
else:
    print("The character is a consonant.")    
#3
num1 = int(input("Enter the first number: "))
if num1 >= 1 and num1 <= 100:
    print("The number is between 1 and 100.")
else:
    print("The number is not between 1 and 100.")
#4
number = int(input("Enter a number: "))
if number%2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")    
#5
marks = int(input("Enter your marks: "))
if marks >= 90 and marks <= 100:
    print("Grade: A+")
elif marks >= 80 and marks < 89:    
    print("Grade: A")    
elif marks >= 70 and marks < 79:
    print("Grade: B+")
elif marks >= 60 and marks < 69:
    print("Grade: B")
elif marks >= 50 and marks < 59:
    print("Grade: C")
elif marks >= 40 and marks < 49:
    print('Grade: D')
else:
    print("Grade: E")    
    
#6






#7
number = int(input("Enter a number: "))
if number % 7 == 0:
    print("The number is divisible by 7.")
else:
    print("The number is not divisible by 7.")

#8




#9






#10
age=int(input("Enter your age: "))
monthly_income=int(input("Enter your monthly income: "))
credit_score=int(input("Enter your credit score: "))
if age >= 21 and age <= 60:
    if monthly_income > 30000:
        print("You are eligible for a loan.")
    else:
        print("You are not eligible for a loan.")
elif credit_score > 700:
    print("You are eligible for a loan.")

else:
    print("You are not eligible for a loan.")    
'''
#11
salary=int(input("Enter your salary: "))
year_of_service=int(input("Enter your years of service: "))
if year_of_service > 5:
    bonus = salary *5/100
    print("Your net bonus amount is:",bonus)
else:
    print("You are not eligible for a bonus.")    