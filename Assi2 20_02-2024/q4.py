#write a program to print all even numbers between 1 and 20 using for loop

num1=int(input("Enter Starting number :"))
num2=int(input("Enter Ending number :"))

for i in range(num1,num2+1,2):
    print(f"Number is even {i}")
