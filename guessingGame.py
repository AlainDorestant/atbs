import random
import sys
print ('i am thinking of a number between 1 and 20')
random_number = random.randint(1,20)
print(random_number)
for guess in range(1,7):
    user = int(input( '# ' + str(guess)+ ': '))
    if user == random_number:
        print("you've guess correctly")
        sys.exit()
        break
    elif (user> random_number):
        print('your guess is too high')
        continue
    elif (user<random_number):
        print('your guess is too low')
        continue
print('out of guesses')
    
    
