cat_names = []
while True:
    print("enter cat name (enter nothin to end program): ")
    name = input()
    if name == '':
        break
    cat_names = cat_names + [name]
print('The cat names are: ')
for name in cat_names:
    print(''+ name)
    