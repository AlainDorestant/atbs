username = 'alain'
password = 'password'
user_input = input('Enter your username: ')

if user_input == username:
    user_pasword = input('Enter passowrd: ')
    if user_pasword == password:
        print('Access granted')
    else:
        print('Access denied')
else:
    print('Access denied')
