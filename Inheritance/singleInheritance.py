#Single Inheritance in inheritance.

"""Single inheritance having one parent class and child class and child class access the all methods,
   propetry,attribute of the parent class."""


class Tata:

    def Nexon(self):

        print(f"I Og of car")

class Curv(Tata):

    def color(self):
        print(f"The color is black")



c1=Curv()
c1.color()
c1.Nexon()

        
