class demo1:
    
    def __str__(self):
        return 'hi' 
    # def __add__(self,other):
    #     self.a=10
    #     other.b=20
    #     return self.a+other.b

class demo2:
   
    def __str__(self):
        return 'hello'
    
d1=demo1()
d2=demo2()
print(d1)
print(d2)
print(d1+d2)

"""
In  python if we print reference variable then internally pyhton
will call __str__() method which always returns string representation
of an address of an object


in python if we print reference variable then it will
display string representation of an address of an object
"""
#DUNDER METHOD
'''
The methods which has suffix and prefix as double underscore(__)
these dunder methods can be called as magic methods because as programer
we no nee to call any methods, automaticaly methods will be called.
'''