#Negative Slicing in tuples

even=(10,20,30,40,50,60,70,80,90,100)
print(even)
print(len(even))
print(id(even))

print(even[0:10:1])

print(even[-1:-11:-1]) #here i used the negative indexing

print(even[-10::])

print(even[-1:-11:-2]) #here will be print 2 steps jump

print(even[-11::]) """here i used the same method"""
print(even[-10::])



