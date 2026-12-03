#task1 
noodles =25*3
print("price of noodles")
juice = 80*2
print("price of juice")
biscuits = 120*1
print("price of biscuits")
grand_total_price = noodles + juice + biscuits
print("grand total price:", grand_total_price)
customer_budget = int(input("enter your budget"))
if customer_budget ==500:
    print("you can buy all items")
else:
    print("you cannot buy all items")    
remaining_money=customer_budget - grand_total_price
print(remaining_money)
shortage_of_money=grand_total_price - customer_budget
print(shortage_of_money)


#task2

python=75
mathematics=65
database=80
networking=45
total_marks=python + mathematics + database + networking
print(total_marks)
average_marks = average_marks = total_marks / 4
print(average_marks)

if average_marks >= 40:
    print("avg of marks is greater than 40")
else:
    print("avg of marks is less than 40 nor equal")


python=int(input("enter your marksof python"))
if python>70:
    print("student scored more than 70")
else:
    print("student didnt scored more than 70")  

networking= int(input("enter your marksnetworking"))
if networking<50:
    print("student scored less than 50")
else:
    print("student scored more than 50")

#task3
total_chocolates=97
number_of_students=12
chocolates_per_student=total_chocolates//number_of_students
chocolates_remaining=total_chocolates%number_of_students
print("chocolates per student:", chocolates_per_student)
print("chocolates remaining:", chocolates_remaining)

#task4
stored_usernames =["ram"]
stored_password = ["python123"]

if 'ram' in stored_usernames and 'python123' in stored_password:
    print("both username and password are correct")
else:
    print("both are incorrect")

username = input("enter your username")
if 'ram' in stored_usernames:
    print("username is incorrect")
else:  
    print("username is correct")

password = input("enter your password")
if 'python123' in stored_password:
    print("password is incorrect")
else:
    print("password is correct")        
  
#task5
bill = int(input("Enter bill amount: "))
member = input("Are you a member? (yes/no): ") == "yes"

discount = bill >= 5000
delivery = bill >= 2000
any_benefit = discount or delivery or member

print("1. Discount:", discount)
print("2. Free delivery:", delivery)
print("3. Member:", member)
print("4. At least one benefit:", any_benefit)

#task6
registered_users = ["ram", "sita", "hari", "gita"]
username = input("Enter username: ")

print("Already registered:", username in registered_users)
print("Available:", username not in registered_users)

#task7
students = 52
bench_size = 3

full_benches = students // bench_size
leftover = students % bench_size
needed = (bench_size - leftover) % bench_size

print("a) Completely full benches:", full_benches)
print("b) Students left over:", leftover)
print("c) Additional students needed:", needed)

#task8
# 1. Item prices and subtotal
momo = 150 * 4
pizza = 400 * 2
coke = 80 * 3
subtotal = momo + pizza + coke

# 2. Check if bill exceeds 1000 and apply 10% discount
exceeds_1000 = subtotal > 1000
discount = (subtotal * 10 / 100) * exceeds_1000
after_discount = subtotal - discount

# 3. VAT (13%), final bill, and split between 3 friends
vat = after_discount * 13 / 100
final_bill = after_discount + vat
each_share = final_bill / 3

print("Subtotal:", subtotal)
print("Exceeds Rs. 1,000:", exceeds_1000)
print("Discount:", discount)
print("After discount:", after_discount)
print("VAT (13%):", vat)
print("Final bill:", final_bill)
print("Each friend pays:", each_share)