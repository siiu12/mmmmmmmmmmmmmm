import sys
for i in range(1, 11):
    print(f"User info from 1 to 10", file=sys.stderr)
   
    user_form_number = int(input(f"Enter your registration form: "))
    email = input(f"Enter your email: ")
    name = input(f"Enter your name: ")
    gender = input(f"Whats your gender: ")
    phone = int(input(f"Enter your phone number: "))
    address = input(f"Enter your address: ")