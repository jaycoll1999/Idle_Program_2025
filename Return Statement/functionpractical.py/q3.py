def fibo():
   range_value = int(input("Enter the range: "))

# Initialize the first two Fibonacci numbers
   a, b = 0, 1

# Print the first Fibonacci number
   print(a, end=" ")

# Continue printing Fibonacci numbers while the next number is within the range
   while b < range_value:
    print(b, end=" ")
    a, b = b, a + b

fibo()    
