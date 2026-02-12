# 6. Write a Python program that checks the temperature and outputs the appropriate suggestion: 
# If the temperature is below 0°C, print "It's freezing!" 
# If the temperature is between 0°C and 15°C, print "It's cold I" 
# If the temperature is between 16°C and 25°C, print "It's a nice day!" 
# If the temperature is above 25°C, print "It's hot!"

temp=int(input('Enter the Temp :'))

if temp < 0:
    print("It's Freezing!")

elif temp <0 or temp < 15:
    print("It's cold I")

elif temp < 16 or temp < 25:
    print("It's a nice day!")

else:
    print("It's hot")
