# Write a program to print numbers Multiply by 7 from 999 to 400 using a for loop. 

num1=int(input("Enter Start Table Number :"))
num2=int(input("Enter End Table Number :"))

num=1

while num<=10:
    Multi=1
    while Multi <=10:
        print(f"{num} * {Multi} ={num*Multi}")
        Multi=Multi+1
    print()
    num=num+1
