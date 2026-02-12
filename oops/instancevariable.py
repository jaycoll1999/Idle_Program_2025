"""instance variable : Instance variable are typically created inside a class using the self keyword.
                          instance variable is instace of class and it is used stored unique
                          data each instance."""

#instace variable Creation.

class Bycycle:

    def __init__(self,company,color,model,price):

        self.company=company
        self.color=color
        self.model=model
        self.price=price

    def cycleInfo(self):

        print(f"The company name is {self.company} and color {self.color}.Their model is {self.model} and price is {self.price}")

b1=Bycycle("Atalas","Balck","24 Classic",10000)
b1.cycleInfo()

b2=Bycycle("Hero","Red","Ranger",5000)
b2.cycleInfo()

b3=Bycycle("Hauser","yellow & Black","Rohans",8000)
b3.cycleInfo()
