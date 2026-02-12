#WAP to find fibonacci series upto given range 0 1 1 2 3 5 8

def fibo():
    num_range=int(input('enter a range:'))
    
    num1, num2= 0, 1
    print(num1, end=" ")

    while num2 < num_range:
        print(num2, end=" ")
        num1, num2=num2, num1+num2    


fibo()
# print(f"The fibonacci Series is {series}")