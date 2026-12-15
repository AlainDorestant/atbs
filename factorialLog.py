import logging 
#logging.disable(logging.DEBUG)eeeeeeeeeeeeee
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s -  %(levelname)s -  %(message)s')
logging.debug('Start of program')

def factorial(n):
    logging.debug('start of factorial('+str(n) + ')')
    total = 1
    for i in range(1,n + 1):
        total = total * i
        logging.debug( "i is " + str(i) + ', total is ' + str(total))
    logging.debug('End of factorial(' + str(n)+')')
    return total
print(factorial(5))
logging.debug('End of program')