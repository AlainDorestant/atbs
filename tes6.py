def char_counter(str,letter):
    count = {}
    for char in str:
          count.setdefault(char,0)
          count[char] += 1
    return count.get(letter, 'letter not found') #returns value for letter

def main():
    str = 'i am the best programmer in the world!'
    letter = input("enter desired letter> ")
    value = char_counter(str,letter)
    print(value)
main()
