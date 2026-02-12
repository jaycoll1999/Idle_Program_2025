#write a program to print cube number from 100 to 80 using for loop

num1=int(input("Enter Start number :"))
num2=int(input("Enter End number :"))

for i in range(num1,num2-1,-1):
    print(i*i*i)
