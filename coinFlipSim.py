import random
def flip_sim(sims):
    heads = 0
    tails = 0
    for i in range(sims):
        num = random.randint(0,1)
        if num == 1:
            heads += 1
            print('heads', end= ' ')
        elif num == 0:
            tails += 1
            print('tails', end=' ')
    return 'tails: '+  str(tails/sims), 'heads: '+ str(heads/sims)

user = int(input('enter number of simulations: ')) 
result = flip_sim(user)
print (result, str(user))

    