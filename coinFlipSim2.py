import random
def coin_sim(flips):
    lst =[]
    
    for i in range(flips):
        num = random.randint(0,1)
        if num == 0:
            num =  ': H'
        else:
            num =   ': T'
        lst.append(num)
    print(lst)
    return lst
def streak (lst):
    #['T', 'H', 'H', 'H', 'H', 'H', 'H', 'T', 'T', 'T', 'T', 'T']
    streak = 0
    ct = 0
    for i in range(1, len(lst)):
        # print('idx: ' + str(i))
        while True:
            # print('lst[i]:  ' + str(lst[i]))
            # print('lst[i - 1]:  ' + str(lst[i- 1]))
    
            if lst[i] == lst[i - 1]:
                ct+= 1
                if ct == 5:
                    ct = 0
                    streak += 1 
            if lst[i] != lst[i - 1]:
                ct = 0
            # print('ct: ' + str(ct))       
            break
                
    return streak
def main():
    
    print("***10 TEST CASE***")
    lst2 = ['H'] * 6
    lst3 = ['H'] * 12
    lst4 = ['T', 'H', 'H', 'H', 'H', 'H', 'H', 'T', 'T', 'T', 'T', 'T']
    lst5 = ['H', 'H', 'H', 'H', 'H', 'T', 'T', 'T', 'T', 'T']
    streaks = 0
    ct = 0
    experiments = 0
    total = 0
   
    for i in range(10000):
        print (f"experiment: {ct}")
        ct+= 1 
       
        while streaks == 0:
            experiments += 1
            print("in loop")
            exp = coin_sim(10)
            streaks = streak(exp)
            #print('streak: '+ str(streaks))
            #print(f'Chance of streak: {streaks/100}')
            
            if streaks > 0:
                print('streak found')
                total += experiments
                print(f'total: {total}')
                print(f"it took {experiments} to get a 6 streak")
                experiments = 0
        streaks = 0 
                
            
        
    #print(f"it took {ct} experiments to get a streak")
    print(f"on average given 10 flips you'll get a 6 streak after {total/10000 } experiments  ")
main()
        
    
        
