# Write a program to print grand total of numbers from 1 to 50

num1=int(input("Enter Starting Range :"))
num2=int(input("Enter Ending Range :"))
sum=0

for i in range(num1,num2+1):
    sum=sum+i
print(f"The Grand Sum of 1 to 50 is:{sum}")
