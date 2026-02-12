#What is inheritance : Inheritance is pilars of oops concpet and having parent class and child clas .
#child class access all the methods ,attributes and propety of parent class is called inheritance.


#Example of Inheritance

#syntax of Inheritance

"""class parentclass :{Baseclass}
   body of parent class

   class childclass :{Derivedclass}
   body of child class
   """

class Parent:

    def property(self):
        print(f"Gadi,Bangala,Paisa,Jaydad")

class child(Parent):

    def sadahaka(self):
        print(f"Majyalkade Aai Aahe")

c1=child()
c1.property()
c1.sadahaka()

    
