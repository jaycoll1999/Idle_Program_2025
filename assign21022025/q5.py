# 5. Write a Python program that checks if a year is a leap year.
#A leap year is divisible by 4, but not divisible by 100, unless it's also divisible by 400.

Year=int(input("Enter a Year :"))

if (Year%4==0 and Year%100!=0) or Year%400==0:
    print("Year is Leap Year")

else:
    print("Year is not Leap Year")


