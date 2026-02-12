#leap year program

list=[]

for leap in range(1900,2025):
    if leap%4==0:
        list.append(leap)
print(list)
print(len(list))
print(type(list))
print(id(list))

