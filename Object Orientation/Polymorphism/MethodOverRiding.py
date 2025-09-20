#in this code we are achiving polymorphism using method over riding
class claculator:
    def calculate(self,a,b):
        print("calculate result of a and b")

class add(claculator):
    def calculate(self,a,b):
        print("addition",a+b)

class sub(claculator):
    def calculate(self,a,b):
        print("substraction",a-b)

class mul:
    pass

res=add()
res.calculate(10,20)

res=sub()
res.calculate(20,10)

res=nul()
res.calculate(20,10)
