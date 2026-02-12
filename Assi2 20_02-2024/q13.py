# Write a program to print numbers Divisible by 7 from 999 to 400 using a for loop.

num1=int(input("Enter Starting Range :"))
num2=int(input("Enter Ending Range :"))

division=1

for j in range(num1,num2,-1):
    division=j/7
    print(f"The Numbers is {division} Divisible by 7")
    
    
