#Nested Function in functions.

a=10
b=20

def f1():
    print("I am in Local Scope")
    m=9421
    n=1999
    print("This is m and n :",m,n)
    print("This is a and b:",a,b)

    def f2():
        print("I am in side nested local scope")
        y=99
        z=100
        print("This is y and z",y,z)
    f2()
f1()        