"""1) Classes : Class is blueprint of object.class having methods,constructor,
                and class varibles ,instance varible contains.

Syntax of class

    class class_name :   #definig class for using class keyword.

        def __init_(self,instance variable):

             pass
   
                """


class Student:              #class declration 

    def __init__(self,name,stid,branch,collegename):   #instance variable or constructor declration using __init_(self):

        self.name=name
        self.stid=stid
        self.branch=branch
        self.collegename=collegename

    def studentInfo(self): #instance Methods here

        print(f"The Student name is {self.name} and student id {self.stid}.The branch is {self.branch} and College name is {self.collegename}")

s1=Student("Vikas",2314,"MCA","Dy Patil College Akrudi")  #object variable value assign to the instace variable.
s1.studentInfo()

s2=Student("Miya",4353,"E & TC","Sits")
s2.studentInfo()

s3=Student("Pakhrau",5343,"BCA","PCCOE")
s3.studentInfo()

              
              
              
              
              
              
