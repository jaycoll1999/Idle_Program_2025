from threading import Thread

class Square(Thread):

    def run(self):
        for i in range(1,11):
            square=i**2
            print(f"The Square of {i} number is {square}")

class Qube(Thread):

    def run(self):

        for i in range(20,31):
            qube=i**3
            print(f"The Qube of {i} number is {qube}")


sq=Square()
sq.start()

qb=Qube()
qb.start()
