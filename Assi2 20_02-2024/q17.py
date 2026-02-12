# Write a program to print numbers Multiply by 7 from 999 to 400 using a for loop. 

num1=int(input("Enter Start Number :"))
num2=int(input("Enter End Number :"))

for i in range(num1,num2-1,-1):
    mul=i*7
    print(f"{i} Multipliction of 7 is :{mul}")
