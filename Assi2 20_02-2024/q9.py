# Write a program to print square numbers from 1 to 30 using a for loop.

num1=int(input("Enter Starting Range :"))
num2=int(input("Enter Ending Range :"))

for num3 in range(num1,num2+1,1):
    print(num3*num3)
