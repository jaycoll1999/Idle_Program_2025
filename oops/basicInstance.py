
#Basic Program to write a instance

class instance:  #Class declration here

    def __init__(self,instance1,instance2,instance3): #instance variable or constructor Declaration.

        self.instance1=instance1
        self.instance2=instance2
        self.instance3=instance3

    def inst(self):  #instance method()

        print(f"The var1 {self.instance1} and var2 {self.instance2}.The var3 {self.instance3}.")

i1=instance("instance variable 1","instance variable 2","instance varilble 3") #object assigning to the instance variable.
i1.inst()


i2=instance("instance variable 11","instance variable 22","instance variable 33")
i2.inst()


i3=instance("instance variable 111","instance variable 222","instance variable 333")
i3.inst()
        
