from threading import Thread   #importing thread libirary

class You(Thread):   #here parent class inherited bye the Thread

    def run(self):    # we here used the run() for the thread implmentation.

        for i in range(10):
            print("You and Me")


class Me(Thread):

    def run(self):

        for i in range(10):
            print("Together Forever 111513112....!!!!")


u=You()
u.start()

m=Me()
m.start()
            

            
