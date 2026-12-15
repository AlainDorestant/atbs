# for i in range(5):
#     print("on this iteration, i is set to: " + str(i))
# this gets u to 4 
# z = 0
# for i in range(100):
#    z = i + (i +1)
# print(z)
# print(list(range(5)))

# i = 0
# while i <5:
#     print('on this iteration i = ' + str(i))
#     i+=1

# for i in range(0,18,3):
#     print(i)
# import random
# a = []
# for i in range(5):
#     x = random.randint(1,10)
#     a.append(x)
# print(a)

import sys
while True:
    print ('Type exit to exit')
    response = input('>')
    if response == 'exit':
        sys.exit()
    print('You typed ' + response + ' .')

    #continue with 'A Short Program: Guess the Number'