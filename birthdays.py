import sys
birthdays = {'BOB':'APR 21', 'MARY':'AUG 12', 'CAROL':'MAY  14'}

try:
    while True:
        name = input("who do you want to know the birthday of? > ")
        if name in birthdays:
            print(f"{birthdays[name]}")
        else:
            print('Birthday unknown')
            new = input("What is thier birthday? > ")
            birthdays[name] = new
            print('database updated')
except KeyboardInterrupt:
    sys.exit()
