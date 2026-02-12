"""Create 2 sets and find if the first set the subset of second set"""

num1={10,20,30,40,50}
num2={20,30,40,10}

num3=num1.issubset(num2) 
print(num3)

num4=num2.issubset(num1)
print(num4)


"""Subset is define as the value contain the first set and another set
   having same value that time we used the issubset()."""
