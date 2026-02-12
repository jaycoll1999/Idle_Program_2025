# 2. Write a Python program that takes Four numbers as input and outputs the largest of the Four. 

#Using if-elif-else

num1=int(input("Enter a Num 1:"))
num2=int(input("Enter a Num 2:"))
num3=int(input("Enter a Num 3:"))
num4=int(input("Enter a Num 4:"))

if num1>num2 & num1>num3 & num1>num4:
    print("Num1 is Greter Number")

elif num2>num3 & num3>num4 & num2>num1:
    print("Num2 is Greater Number")

elif num3>num4 & num3>num2 & num3>num1:
    print("Num3 is Greater Number")

else:
    print("Num4 is Greater Number")
    

