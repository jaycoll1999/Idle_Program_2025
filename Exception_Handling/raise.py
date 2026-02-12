# Custom Exception in python

age=eval(input("enter a age :"))

try:
    if age>=21:
               print("You Can Marry him")
        
        
    else:
        raise ValueError("Invalid age")

except ValueError as msg:
    print(msg)  #here pass the invalid age msg


    

