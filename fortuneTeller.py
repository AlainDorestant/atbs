import random
def fortune_teller(num):
    if num == 1:
        return "yes"
    if num == 2:
        return "no"
    if num == 3:
        return "maybe so"

input("Ask a yes or no question: ")
random_num = random.randint(1,3)
fortune = fortune_teller(random_num)
print(fortune)
