#nested function in python()

def f1():
    print("i am in local Scope")
    def f2():
        print("i am nested local scope")
    f2()

f1()        