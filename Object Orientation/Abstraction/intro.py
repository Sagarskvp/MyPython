'''
Abstraction helps in hide complexity and only express the necesary parts of a system.
Abstraction is only helps in (identify) design process which should be hide which should be shown to user
and this can be done by the encapsulation
'''
# class shape:
#     def __init__(self,name):
#         self.name=name
#     def area(self):
#         print("logic to calculate area")

# class circle(shape):
#     def __init__(self,name):
#         super().__init__(name)

# c1=circle('circle')
# c1.area()

from abc import ABC,abstractmethod
class demo1(ABC):
    pass
d1=demo1()

'''
If abstract class doesnt have any method then object
for tht abstract class can be created.'''

class demo2(ABC):
    def disp2(self):
        print('inside disp2')
d2=demo2()
d2.disp2()

'''
If abstract class have only concrete method then object
for tht abstract class can be created and concrete
can be invoked(called).
'''

class demo3(ABC):
    def info(self):
        print("inside info")
    
    @abstractmethod
    def disp3(self):
        print("inside disp3")

class demo4(demo3):
    
    
    def disp3(self):
        print("disp3 implemented in demo4")

d4 = demo4()
d4.info()
d4.disp3()
# d4.info()   #error because in parent class there is obstract method so we cant create obeject
# d4.disp3()

