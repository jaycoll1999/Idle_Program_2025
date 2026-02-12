# object oriented Programig in Python

"""1) Classes : Class is blueprint of object.class having methods,constructor,
                and class varibles ,instance varible contains.
                
   2) Object  : Object is instance of class, When object is created that time
                constructor is automatically is intilaze and assign instance variable value 
                to the object internally using self() .
                
   3) constructor: constructor is special method to intilze using __init_ for the assign instance
                   variable to the object.when the object is created then constructor automatically
                   intialze.we don't call the constructor.
                   
   4) Variable : 1) instace variable (2)class variable
   
   5) instance variable : Instance variable are typically created inside a class using the self keyword.
                          instance variable is instace of class and it is used stored unique
                          data each instance.
                          
   6) class or static : Class or static variables is outside contructor .
                        Class variables (also called static variables) are shared across all instances of a class.
                        They are defined outside instance methods and belong to the class rather than any specific instance.


   
   7) Methods : (I) instance Methods : Operate on instance variables and require an instance of the class.
                                       The first parameter is always self.
                                       we can define instance class Methods in class.
                                       
                (II) class Methods : Operate on class variables (shared by all instances).
                                     Defined using @classmethod and take (cls) as the first parameter.
                                     we can define multiple class Methods in class.
                                     
                (III) static Methods : Do not operate on instance or class variables.
                                       Defined using @staticmethod.we can define multiple static
                                       Methods in class.
"""
