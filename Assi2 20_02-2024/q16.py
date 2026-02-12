# Write a program to print numbers multiply by 3 from 90 to 220 using a for loop.

num1=int(input("Enter Start Number :"))
num2=int(input("Enter End Number :"))


for i in range(num1,num2+1,1):
    mul=i*3
    print(f"Multipliction is {mul}")
