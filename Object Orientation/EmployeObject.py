#to initialize the instance variable constructor is required
#and it will be called automatically when object was created

class employee:
    company_name='code'       #class based variable
    def __init__(self,name,agee,desig):
        self.name=name
        self.age=agee
        self.desig=desig
    
    def login(self,time):
        print(f"{self.name} is logged in at {time}")

    def logout(self,time):
        print(f"{self.name} is loggedout at {time}")

    def work(self,hours):
        print(f"{self.name} is worked for {hours}")

    def getdetails(self):
        print('Employee Name:',self.name)
        print('employee age',self.age)
        print('employee designation:',self.desig)

e1=employee('sagar',23,'developer')
e2=employee('sk',22,'SDE')
e3=employee('pk',34,'manager')


e1.getdetails()
e2.getdetails()
e3.getdetails()
e1.login(2)