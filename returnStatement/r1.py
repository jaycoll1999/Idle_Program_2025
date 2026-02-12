"""return statement in function
   note: if we want to use /access local scopes variable in global scope we
   need to use return keyword."""

#syntax of return

"""def function_name():
   body_of_function /
   logic
   return variable1,variable2,...

variable_name=function_name"""

#Example

x=100
def add():

    print(x)
    a=10
    b=20
    print(a+b)

    return a,b

a,b=add()
print(f"access local scope variable in global scope a is {a} and b is {b}")
