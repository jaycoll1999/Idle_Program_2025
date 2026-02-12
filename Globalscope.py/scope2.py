"""We can't access the local Variable in global Scope .
   it will Return a name Error"""


print("We are in global scope")

a=20
b=30

print(a+b)
#print(c+d)   # here we can't access the local scope variable in global scope.

def scope():

    c=30
    d=50
    print("We are in local scope")
    print(f"The local scope addtion in local scope is {c+d}")
    print(f"The Global Scope addtion in local scope is {a+b}")   # here we can access the global variable in local scope.

scope()    
