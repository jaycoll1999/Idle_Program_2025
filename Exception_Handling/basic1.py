# Using try & except block in exception handling.

num1=eval(input("enter a number 1:"))
num2=eval(input("enter a number 2:"))

try:
    div=num1/num2
    print("The division is",div)

except ZeroDivisionError as msg:
    print(msg)
    print("The ZeroDivisionError")


else:
    print("The exception not handle")

finally:
    print("Close the program")

print("The Calculation is over")











          
