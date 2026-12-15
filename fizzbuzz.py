user = int(input("Enter an integer: "))
if (user%5 == 0 and user%3 == 0):
    print("fizzbuzz")
elif user%3 == 0:
    print('fizz')
elif user%5 == 0:
    print('buzz')

else:
    print(user)



