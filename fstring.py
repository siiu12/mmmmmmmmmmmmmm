'''
name = 'krishna rana'
marks = 90
#heello ram
#your marks are 90
print('hello',name,'\n your marks are',marks)
print('hello' + name + '\n your marks are' + str(marks))
print('hello %s your marks is %d' % (name, marks))
print('hello {1} your marks is {0}'.format(name, marks))

customer_name = 'krishna rana'
amount= 7000
txn_date = '02-Dec-2026'
bank_name = 'Nabil Bank'
print(f'Dear {customer_name}, \n Your account has been credited by NPR {amount} on {txn_date}  \n Thank you for banking with {bank_name}.')


bank_name = 'globa'
result = bank_name.center(13,'*')
print(result)
print(bank_name.rjust(10,'*'))
print(bank_name.ljust(10,'*'))
'''
customer_name = 'Krishna Rana'
amount = 7000
txn_date = '02-Dec-2026'
bank_name = 'Global Bank'
print('=' *40)
print(bank_name.upper().center(40))
print('=' *40)
print(f'Account Holder:      {customer_name}')
print(f'Date:                {txn_date}')
print(f'Amount:              NPR {amount}')