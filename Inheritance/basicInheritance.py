"""Inheritance : Inheirtance is deoends upon parent class and child calss relationship and child class
   inherit the all parent class properties.This called as inheritance ."""

"""class baseclassname:
   base calss body
   child class(baseclass):
   body of child class

   """

class Baseclass:

    def __init__(self,name,age,college):

        self.name=name
        self.age=age
        self.college


    def bclass(self):
        print(f"The name is {self.name} and age is {self.age} .The college name is {self.college}")

class child(Baseclass):
        def childclass(self):
            print(f"My father name is {self.name}")

n1=Baseclass("vikas",40,"SITS")
n1.bclass()

n2=child(baseclass)
