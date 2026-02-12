#Slicing In tuples

even=(10,20,30,40,50,60,70,80,90,100)
print(even)
print(type(even))
print(len(even))

#Access data from
"""Slicing Depends upon two way
   1)Positive Slicing (Left to Right).
   2)Negative Slicing (Right to left).

   When We used the Slicing When we requried one or more than element
   accessing that time we used slicing .
   slicing consist of two types 1)positive & 2)Negative"""

print(even[0:10])  #positive indexing

print(even[0::])
print(even[0:])

print(even[:10])
print(even[::10])

print(even[0:8:2])
print(even[4:10:1])



