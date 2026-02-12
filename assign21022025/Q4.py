# 4. Write a Python program that takes the three sides of a triangle as input and checks if it is an equilateral, isosceles, or scalene triangle. 
# Equilateral: All three sides are equal.
# isosceles:Two side are equal.
# Scalene: all sides are different.

s1=int(input("Enter Side 1:"))
s2=int(input("Enter Side 2:"))
s3=int(input("Enter Side 3:"))

if s1==s2==s3:
    print("All sides are Equilateral")

elif s1==s2 or s2==s3 or s3==s1:
    print("The Sides are isosceles")

else:
    print("The sides are Scalene")
    
