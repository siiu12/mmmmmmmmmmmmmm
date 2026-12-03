'''
battery = 15
if battery < 20:
    print("battery is low, please charge your phone")

age=int(input("enter your age:"))
if age>=18:
    print("he can watch the movie")
else:
    print("he cannot watch the movie")        

marks=int(input("enter your marks:"))
if marks>=40:
    print("he is pass") 
else:
    print("he is fail")    

bank_balance=5000
withdraw=3000
if bank_balance>=withdraw:
    bank_balance=bank_balance-withdraw
    print("withdrawal successful")
    print("remaining balance:", bank_balance)
else:
    print("insufficient balance")    

marks=int(input("enter your marks:"))
if marks>=90 and marks<=100:
    print("grade A+")
elif marks>=80 and marks<90:
    print("grade A")
elif marks>=70:
    print("grade B+")    
elif marks>=60:
    print("grade B")    
elif marks>=50:
    print("grade C+") 
elif marks>=40:
    print("grade C")
else:
    print("fail")           

first_name=input("enter your first name:")
last_name=input("enter your last name:")
email=input("enter your email:")
reenter_email=input("reenter your email:")
new_password=input("enter your password:")

if first_name == "":
    print('first name cannot be empty')
elif not first_name.isalpha():
    print('first name should contain only letters')
elif last_name == "":
    print('last name cannot be empty')
elif not last_name.isalpha():
    print('last name should contain only letters')
elif "@" not in email or ".com" not in email:
    print('email must contain "@" and ".com"')
elif len(new_password) < 6:
    print('password must be at least 6 characters long')
elif email != reenter_email:
    print('email addresses do not match')
else:
    print('registration successful')        
'''
num = int(input("Enter a number: "))
if num > 0:
    print("Positive")
elif num == 0:
    print("Zero")
else:
    print("Negative")

word = input("Enter a word: ")
if word.lower() in ['a', 'e', 'i', 'o', 'u']:
    print("The word contains vowels.")
else:
    print("The word is consonants.")    

num1 = int(input("Enter the first number: "))
if num1 >= 1 and num1 <= 100:
    print("The number is between 1 and 100.")
else:
    print("The number is not between 1 and 100.")

number = input("Enter a number: ")
if number%2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")    

    








    