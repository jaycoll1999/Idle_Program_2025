
#We pass only single value in return statement
def square():
    num=int(input('enter a num :'))
    square=num*num
    return square

sq=square()
print(f"The square of num is {sq} ")