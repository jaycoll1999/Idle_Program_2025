#Mix Variable operation in function

"""Global Variable and Local Variable in function."""

num1=int(input("enter a number 1:"))    #Global Variable
num2=int(input("enter a number 2:"))    #Global Variable

Mul=num1*num2
print("I am in the Global Scope")
print(Mul)    #Accessing Global Variable in Global Scope.

def operation():

    mul=num1*num2
    print(mul)  #Accessing Global Variable in Local Scope.

    num3=int(input("enter a number 3:"))  #Local Variable
    num4=int(input("enter a number 4:"))  #Local Variable

    Div=num3/num4
    print("I am at the Local Scope")
    print(Div)   #Accessing Local Variable in Local Scope.

operation()    


