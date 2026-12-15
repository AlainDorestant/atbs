import random
import sys
print("(r)ock " " (p)aper" " (s)cissors")
win = 0
loss = 0
ties = 0

while True:
    print(str(win) + ' Wins ' + str(loss) + ' loss ' + str(ties) + ' ties ')
    user = input(" Enter your move: (r)ock (p)aper (s)cissors (q)uit: ")
    if user == 'r':
        user = 1
        print("Rock versus...")
    if user == 'p':
        user = 2
        print("paper versus...")
    if user == 's':
        user = 3
        print("scissors versus...")
    if user == 'q':
        print("game over")
        sys.exit()

    random_num = random.randint(1,3)
    if random_num == 1:
        print('ROCK')
    if random_num ==2:
        print ("PAPER")
    if random_num ==3:
        print("SCISSORS")

    if user == random_num:
        print("it's a tie")
        ties += 1
        continue
    elif user == 1 and random_num == 2:
        print('you lost')
        loss += 1
        continue
    elif user == 1 and random_num == 3:
        print('you win')
        win += 1
        continue
    elif user == 2 and random_num == 1:
        print('you win')
        loss += 1
        continue
    elif user == 2 and random_num == 3:
        print('you win')
        win += 1
        continue
    elif user == 3 and random_num == 1:
        print('you win')
        win += 1
        continue
    elif user == 3 and random_num == 2:
        print('you win')
        win += 1
        continue
    



