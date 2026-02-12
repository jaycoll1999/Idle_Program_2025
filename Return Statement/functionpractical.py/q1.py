#WAP to find the factorial of given number.

def fact():
    num=int(input('enter a num :'))
    fact=1
    ans=num*num

    return ans

factorial=fact()
print(f"The factorial of num is {factorial}")