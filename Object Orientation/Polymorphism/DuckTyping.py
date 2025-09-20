# is the process sothing which exhibits in many forms is called polymorphism
#example : method overloading , method overriding, 

class claculator:
    print("calculate result of a and b")

class add:
    def calculate(self,a,b):
        print("addition",a+b)

class sub:
    def calculate(self,a,b):
        print("substraction",a-b)

class mul:
    pass

# res=add()
# res.calculate(10,20)

# res=sub()
# res.calculate(20,10)

def permit(res,a,b):
    if type(res).__name__=='mul':
        print('mul class doesnot have calculate()')
    else:
        res.calculate(a,b)
permit(add(),10,20)
permit(sub(),20,10)
permit(mul(),10,20)

#duck typing
'''
if it walks like a duck
quaks like a duck then it is duck 
'''