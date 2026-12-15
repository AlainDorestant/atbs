def divide(num1,num2):
    try:
        return num1/num2
    except ZeroDivisionError:
        print('cant divide by zero')

def main():
    user1 = int(input('first number: '))
    user2 = int(input('second number: '))
    out = divide(user1,user2)
    print(out)
main()