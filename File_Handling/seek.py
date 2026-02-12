"""seek:it will move the current postion of the cursor"""

f=open("tell.txt","r")
f.seek(0)
print("Current postion of the cursor is:",f.tell())
print(f.read())
f.close()

f=open("tell.txt","r")
f.seek(5)
print("Current postion of the cursor is:",f.tell())
print(f.read())
f.close()

f=open("tell.txt","r")
f.seek(10)
print("Current postion of the cursor is:",f.tell())
print(f.read())
f.close()
