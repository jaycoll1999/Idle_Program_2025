#Global Variable in Functions

num1=int(input("Enter a num1:"))  """The num1 & num2 are Global Variable"""
num2=int(input("Enter a num2:"))

def numAdd(): """Function Declaration"""
    add=num1+num2
    print(add)

numAdd()   """function Call"""  
