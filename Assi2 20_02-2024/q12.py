# Write a program to print numbers Divisible by 3 from 90 to 220 using a for loop.

num1=int(input("Enter Starting Range Number :"))
num2=int(input("Enter Ending RangevNumber :"))

for num3 in range(num1,num2+1,3):
    print(f"The Number is {num3} Divisible by 3")
