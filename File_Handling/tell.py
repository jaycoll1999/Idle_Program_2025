"""tell:it will show the current postion of the cursor"""

f=open("tell.txt","r")
print(f.tell())
print(f.read(25))
f.close()


f=open("tell.txt","r")
print("Current postion of cursor",f.tell())
print(f.read())
f.close()
