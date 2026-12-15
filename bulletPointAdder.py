import pyperclip
##### MY WAY###### 
# def add_bpoints(text):
#     txt_lst = text.split('\n')
#     # print(txt_lst)
#     txt_lst.insert(0,'\n')
#     #print(txt_lst)
#     new = '\n * '.join(txt_lst)
#     new =  new.lstrip('\n')
#     return new

# def main():
#     user = pyperclip.paste()
#     print(add_bpoints(user))
# main()

def add_bpoints(text):
    new = text.split('\n')
    #print(new)
    for i in range(len(new)):
        new[i] = '* ' + new[i]
    new = '\n'.join(new)
    return new 

def main():
    user = pyperclip.paste()
    print(add_bpoints(user))
main()


