import copy
VOWELS = ('a', 'e', 'i', 'o', 'u', 'y')
VOWEL_ENDING = 'yay'
CON_ENDING = 'ay'
PUNC = ['.','!','?']
def split(lst):
    lst = lst.split()
    for i in range(len(lst)):
        lst[i] =list(lst[i])

    return lst
def is_punc(lst):
    for i in range(len(lst)):
        if lst[i] in PUNC:
            return True
    return False

def join(lst):
    # print(f'join1 {lst}')
    cpy = copy.deepcopy(lst)
    for wrd in range(len(cpy)):
        for i in range (len(lst[wrd])):
            if  cpy[wrd][i] in PUNC:
                lst[wrd].remove(cpy[wrd][i])
                lst[wrd].append(cpy[wrd][i])
        lst[wrd] = "".join(lst[wrd])
            
           
    lst[wrd] = "".join(lst[wrd])
       #print(f'join2 {lst}')

    lst = " ".join(lst)
    return lst

def pig_latin(str):
    str1 =str.split()
    # print(str1)
    str = split(str)
    str_cpy = copy.deepcopy(str)
    # print(f"str_cpy: {str_cpy}")
    # print (f"str:{str}")

    i = 0
    for wrd in range(len(str_cpy)):
        # print(f'curr wrd {str_cpy[wrd]}')
        end = ''
        for ltr in range(len(str_cpy[wrd])):
            tracker = str_cpy[wrd]
            if str_cpy[wrd][0].lower() not in VOWELS and str_cpy[wrd][ltr].isalpha():
                if (str_cpy[wrd][ltr].lower() in VOWELS):
                    break
                while i<len(str_cpy[wrd]) and  str_cpy[wrd][i].lower() not in VOWELS:
                    tracker2 = str_cpy[wrd][i]
                    end += str_cpy[wrd][i]
                    # print(f'this is the end: {end}')
                    last_removed = end[-1]
                    str[wrd].remove(last_removed)
                    i+=1
            elif(str_cpy[wrd][ltr] in VOWELS and ltr != 0):
                str[wrd].append(end + CON_ENDING)
            elif(str_cpy[wrd][ltr].lower() in VOWELS and ltr == 0):
                if (str1[wrd].isupper() and len(str1[wrd])>1):
                    str[wrd].append(VOWEL_ENDING.upper())
                else:
                    str[wrd].append(VOWEL_ENDING)
                break
            elif(str_cpy[wrd][ltr] in PUNC):
                break
        if ((str_cpy[wrd][0].lower() not in VOWELS) and (str1[wrd].isalpha() or is_punc(str_cpy[wrd]))):
            if (str1[wrd].isupper() and len(str1[wrd])>1):
                str[wrd].append(end.upper() + CON_ENDING.upper())
        
            else:
                str[wrd].append(end.lower() + CON_ENDING)             
            i =0 
    str[0][0] = str[0][0].upper()
    str = join(str)
    return str
                   
                
def main(): 
    sentence = input("Enter the English message to translate into pig latin:")
    pig = pig_latin(sentence)
    print(pig)


main()