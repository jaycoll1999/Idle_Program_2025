#Negative Indexing in tuples

name=("Anjali","Gayatri","Komal","Swapnali","Kajal","Rohini","Akshata","Katrina","Emma","kylee")
print(name)
print(len(name))
print(id(name))
print("\n")

"""Indexing Always Start should be 'zero'
   1)Positive Indexing (Left to Right)
   2)Negative Indexing (Right to Left)"""

print(name[-10::])
print("\n")
print(name[-10:-1])

print(name[-10:-1:2])
print("\n")

print(name[-1:-11:-1])
print("\n")

print(name[-1:-11:-3])

