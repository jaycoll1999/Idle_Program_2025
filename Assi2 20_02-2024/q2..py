#Write a program that calculate the sum of numbers from 1 to 100 using a for loop.

num1=int(input("enter a num 1:"))
num2=int(input("enter a num 2:"))

sum=0

for i in range(num1,num2+1,1):
    sum=sum+i
print(sum)
    
