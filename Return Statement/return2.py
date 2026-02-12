#using two values in return in statement

def square():
    num=int(input('enter a num :'))
    square=num*num
    return square,num

sq,num=square()
print(f"The square of the {num} is {sq} ")