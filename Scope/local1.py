"""We can change the local varible value inside the scope
   beacuse the scope is limited for the function so thats why we can change
   the value of local variable."""

def numDiv():
    num1=int(input("enter a num1 :"))
    num2=int(input("enter a num 2:"))

    div=num1/num2
    print(div)

    num1=num1+1
    print(num1)
    
numDiv()

