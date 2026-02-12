"""Create 2 float sets and find thier union"""

s1={10.10,20.20,30.30}
s2={40.40,50.50,60.60}

s3=s1.union(s2)
print(s3)

s4=s2.union(s1)
print(s4)


print(s1.difference(s2))
print(s2.difference(s1))

