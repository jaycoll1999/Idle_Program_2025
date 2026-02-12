# Write a program to leap year from 2000 to 2060 using a for loop.

num1=int(input("Enter Starting Range Year :"))
num2=int(input("Enter Ending Range Year :"))

for num3 in range(num1,num2+1,4):
    print(f"The Year is Leap {num3} Year")
    
