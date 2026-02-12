#Accessing Global & Local Variable in Functions.

print("I am in global Scope")


a=10
b=20
print(f"Global Variable Accessing in Global Scope a is {a} and b is {b}")
print(" ")

def fun():

    c=30
    d=40

    print("I am in Local Scope")
    print(f"Local Variable accessing in Local Scope c is {c} and d is {d}")

fun()
#print(f"Global Variable Accessing in Global Scope a is {a} and b is {b}")
