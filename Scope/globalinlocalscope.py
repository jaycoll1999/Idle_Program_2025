"""Try to update global scope variable in local scope with global keyword"""

print("I am in the Global Scope")

x=100
y=200 

def numDiv():
    
    global x  #using Global keyword we can update global variable in local scope.
    
    print("I am in the local Scope")
    
    x=x+1 #Try to update global scope variable in local Scope with global keyword

    print("Updated global Variable is",x)

numDiv()   
print("Global Variable",x,y) 
