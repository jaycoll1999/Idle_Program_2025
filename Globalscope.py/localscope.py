"""Local Scope in function the local variable are define local scope which are
   accessible only in local scope block/body."""

a=10
b=30
#here we can access easily global variable whole the program.
add1=a+b
print(add1)
print("i am in global scope")

def scope():
    add=a+b    # here we can also access the global variable.
    print(add)

    m=30   #local varialbe.
    n=20   #local variable.
    # here we can only access local variable in local scope only.
    sub=m-n
    print(sub)
    print("I am in local Scope")

scope()    

    
