def collatz(number):
    if number % 2 == 0:
        return number//2
    else:
        return 3  * number + 1
    
try: 
    user = int(input('pick a number: '))
    curr = user
    while curr != 1:  
        print (curr , end = ' ')
        curr = collatz(curr)
    print('1')
    
except ValueError:
    print('invalid input')
    





