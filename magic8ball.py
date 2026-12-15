import random

fortunes = ['yes',
            'no',
            'maybe so']

print('ask a yes or no answer')
input('>')
#print(fortunes[(random.randint(0,len(fortunes)-1))])
print(random.choice(fortunes))