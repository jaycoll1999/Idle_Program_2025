# we use here multithreading in python

import threading  #here i import thread file
import time     #here i import time file

def func(seconds):

    print(f"I am sleeping {seconds} seconds")
    time.sleep(seconds)



t1=threading.Thread(target=func,args=[5])
t2=threading.Thread(target=func,args=[3])
t3=threading.Thread(target=func,args=[1])

t1.start()
t2.start()
t3.start()

    
