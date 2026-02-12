"""Local Variables in functions
1)Local Variable Are limited for the inside functions scope.
2)The life span of Local Variable is limited for the inside Functions scope.
3)We can't change the local varible value inside the scope.
"""


#Declaration of Local Variables.

def numSub():
    num1=int(input("enter a num1:")) #num1 is Local Variable. 
    num2=int(input("enter a num2:")) #num2 is local variable.

    sub=num1-num2
    print(sub)

numSub()    
