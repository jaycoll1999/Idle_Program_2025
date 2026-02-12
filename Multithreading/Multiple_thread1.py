# Multple Thread are only excuted when the thread call is given
"""Using start() we can call the thread and implmented
   also we had used the run() for the thread implmentation

   thread excution depends upon
   1)from threading import Thread
   2)run(self):
   3)t.start() thread call is important here"""



from threading import Thread

class Add(Thread):

    def run(self):

        for i in range(1,51):
            add=i+i
            print(f"The addtion of {i} number is {add}")

class Sub(Thread):

    def run(self):

        for i in range(50,101):
            sub=i-1
            print(f"The Subtarction of {i} number is {sub}")


addtion=Add()
addtion.start()

subtarction=Sub()
subtarction.start()
            
            
