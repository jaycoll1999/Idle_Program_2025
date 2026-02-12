"""Global Scope : Entire outside of functions is called global Scope.
   global Variable we can access in the local scope but we cant access the
   local varible in global scope beacuse the local scope is limited for the
   local scope functions."""

a=10     # Global Variable
b=20     # Global Variable
print("I am in global scope")

def sum():
    ans=a+b
    print(f"The Addtion of two number is {ans}")

sum()    

    
