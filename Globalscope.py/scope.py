# global Scope and Local Scope in function.

print("I am in global scope")

a=30
b=40

def fun():

    print("I am at the Local Scope")

    c=50
    d=50

    #accessing local variable in local function.

    print(f"Access Local Variable in Local Scope c is {c} and d is {d}")

    #Accessing Global variable in Local Scope.

    print(f"Accessing Global Variable in Local Scope a is {a} and b is {b}")

#Accessing Global variable in Global Scope .
print(f"Accessing Global Variable in Global Scope a is {a} and b is {b}")

fun()
