message = 'It was a bright cold day in April, and the clocks were striking thirteen.'
dict = {}
for char in message:
    dict.setdefault(char,0)
    dict[char]+=1

print(dict)
