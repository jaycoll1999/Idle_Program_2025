"""Create 2 sets and check if the first set is the superset of second set"""

s1={60,70,80,90,100}
s2={60,70,80,90}

s3=s1.issuperset(s2)
print(s3)

s4=s2.issuperset(s1)
print(s4)

