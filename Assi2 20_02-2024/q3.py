#Write a program to print the multiplication table of the givrn number from 1 to 10 using for or while loop

num1=int(input("Enter a Num 1:"))
num2=int(input("Enter a Num 2:"))

for i in range(num1,num2+1,1):
    print(f"\ntable {i}:")
    for j in range(1,11):
        print(f"{i}*{j}={i*j}")
        
