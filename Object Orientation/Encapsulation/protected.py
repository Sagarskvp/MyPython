#provides security to most important data is called encapsulation
#it wrap the most important data and avoid direct accessibility

class demo1:
    def __init__(self,name):
        self._name=name         #protected variable
    def disp1(self):
        print(self._name)
d1=demo1('sagar')
print(d1._name)
d1.disp1()

class demo2(demo1):
    def disp2(self):
        print(self._name)

d2=demo2('nithish')
print(d2._name)
d2.disp2()

class demo3:
    def disp3(self):
        print(d1._name)

d3=demo3()
d3.disp3()

'''
The variables which are public can be accessed inside the same class ,
outside of any class , inside the child classs and 
inside non child class.

The variable which are protected should be accessed
inside same class and inside the child class and this is
programers duty to follow this rules.
'''