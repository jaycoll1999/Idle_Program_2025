#WAP to take input of name ,city and age from the user and return it and try to print it
#hello,rohan your age is 20 and you belongs to pune

def info():
    name=str(input("enter a name :"))
    city=str(input('enter a city :'))
    age=int(input("enter a age :"))

    return name,city,age
name,city,age=info()
print(name)
print(city)
print(f"{name} your age is {age} and you belongs to {city}")