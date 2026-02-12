"""Tuples are Comma Seperated value Heterogeous data
   its maintain the inseration of order."""
"""1)We cant update the data in tuples.
   2)We cant add the data in tuples.
   3)Tuples are immutable and allows repeated value
   4)Tuples=().
   5)using indexing and Slicing We can acces the data frm tuples"""


t1=(10,20,30,10,30,20,20.20,"jaycall",20+20j)
print(t1)
print(type(t1))

"""Using Concatination we can add the data"""
t2=(100,200,"mahakal",10.10)
t3=t1+t2
print(t3)

print(type(tuple))

del t3
#print(t3)

