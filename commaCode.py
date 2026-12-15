def comma_code(lst):
    new_str = ''
    for index, item in enumerate(lst):
        print(str(index)  + item)
        if index != len(lst)-1:
            new_str += item + ', '
        if lst[-1] == lst[0] and index == len(lst)-1:
            new_str+= 'and ' + item 
    return new_str


def main():
    lst1 = ['apples']
    result = comma_code(lst1)
    print(result)
main()

