# Try to update global scope variblw in local scope usnig global keyword.

x=10
y=20

print(f"The addtion of global scope is {x+y}")

def scope():

    #here we can update global variable in local scope using global keyword.

    global x
    global y

    print("We are in local scope")

    x=x+1
    y=y+1

    print(f"updated value of x is {x}")
    print(f"updated value of y is {y}")
scope()

print(f"The global scope value of x is {x}")
print(f"The global scope value of y is {y}")


"""We can't change the global variable value in local scope without using global keyword in local scope if
   we want to change global variable value in local scope then we will use the global keyword in local scope. """
